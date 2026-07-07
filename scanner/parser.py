from pathlib import Path
import xml.etree.ElementTree as ET

from models.api import ApiInfo
from models.flow import FlowInfo
from models.transform_message import TransformMessageInfo
from models.dw_component import DWComponent
from models.enums import DWComponentType
from classifier.classifier import DWClassifier
from analyzer.complexity import DWComplexityAnalyzer
from advisor.migration_advisor import MigrationAdvisor
from utils.hash_utils import HashUtils


MULE_NS = {
    "mule": "http://www.mulesoft.org/schema/mule/core"
}

NS = {
    "mule": "http://www.mulesoft.org/schema/mule/core",
    "ee": "http://www.mulesoft.org/schema/mule/ee/core"
}


class Parser:
    def __init__(self):
        self.classifier = DWClassifier()
        self.complexity = DWComplexityAnalyzer()
        self.migration = MigrationAdvisor()

    def parse_api(self, project_path, xml_files):

        api = ApiInfo(
            name=Path(project_path).name,
            path=str(project_path)
        )

        for xml in xml_files:

            api.flows.extend(
                self.parse_flows(xml)
            )

        return api

    def parse_flows(self, xml_file):

        tree = ET.parse(xml_file)
        root = tree.getroot()
        transforms = root.findall(".//ee:transform", NS)
        print(f"\nArchivo: {xml_file}")
        print(f"Transforms encontrados: {len(transforms)}")
        for t in transforms:
            print(t.attrib)
        

        flows = []

        try:

            tree = ET.parse(xml_file)

            root = tree.getroot()

            flow_elements = []

            flow_elements.extend(root.findall(".//mule:flow", NS))
            flow_elements.extend(root.findall(".//mule:sub-flow", NS))

            print(f"Flows encontrados: {len(flow_elements)}")

            for flow in flow_elements:

                print("Flow:", flow.attrib.get("name"))

                flow_info = FlowInfo(
                    name=flow.attrib.get("name", "UNKNOWN"),
                    file=str(xml_file)
                )

                flow_info.transform_messages = self.parse_transform_messages(
                    flow,
                    xml_file
                )

                flows.append(flow_info)

        except Exception as ex:

            print(f"Error parsing {xml_file}")

            print(ex)

        return flows
    
    def parse_transforms(self, flow):
        pass

    def parse_transform_messages(self, flow, xml_file):

        messages = []

        print("FLOW:", flow.attrib.get("name"))
        print("TAG:", flow.tag)

        for child in flow:
            print(child.tag)

        transforms = flow.findall(".//ee:transform", NS)

        for transform in transforms:

            tm = TransformMessageInfo(
                name=transform.attrib.get(
                    "{http://www.mulesoft.org/schema/mule/documentation}name",
                    "Transform Message"
                ),
                file=str(xml_file)
            )

            tm.components = self.parse_components(transform)

            messages.append(tm)

        return messages
    
    def parse_components(self, transform):
        import uuid
        
        components = []

        component_map = [
            ("set-payload", DWComponentType.PAYLOAD),
            ("set-variable", DWComponentType.VARIABLE),
            ("set-attributes", DWComponentType.ATTRIBUTES)
        ]

        for tag_name, component_type in component_map:

            elements = transform.findall(f".//ee:{tag_name}", NS)

            for element in elements:
                print("ELEMENT TAG:", element.tag)
                print("ATTRIB:", element.attrib)

                script, resource, is_resource = self.extract_script(element)
                script_hash = HashUtils.calculate_hash(script)
                if script:
                    category = self.classifier.classify(script)
                    result = self.complexity.analyze(script)
                else:
                    category = self.classifier.classify("")
                    result = self.complexity.analyze("")

                print("=" * 80)
                print(f"Componente: {component_type.name}")
                print("SCRIPT ENCONTRADO:")
                print(script[:300] if script else "<<VACÍO>>")
                print("=" * 80)

                component = DWComponent(
                    component_type=component_type,
                    name=element.attrib.get("variableName", ""),
                    output=self.extract_output(script),
                    inline=not is_resource,
                    resource=resource,
                    script=script,
                    lines=self.count_lines(script),
                    category=category,
                    complexity=result.level,
                    complexity_score=result.score,
                    hash=script_hash,
                    id=str(uuid.uuid4())
                )

                migration = self.migration.analyze(component)

                component.migration_score = migration.score
                component.migration_level = migration.level
                component.migration_reasons = migration.reasons

                components.append(component)

        return components
    
    def extract_script(self, element):
        """
        Extrae el DataWeave desde un componente.
        Retorna:
            script (str)
            resource (str)
            is_resource (bool)
        """

        #
        # Caso 1 - Script inline
        #
        if element.text and element.text.strip():
            return (
                element.text.strip(),
                "",
                False
            )

        #
        # Caso 2 - CDATA
        #
        for child in element.iter():
            if child.text and child.text.strip():
                text = child.text.strip()
                if "%dw" in text:
                    return (
                        text,
                        "",
                        False
                    )

        #
        # Caso 3 - Archivo .dwl
        #
        resource = element.attrib.get("resource")
        if resource:
            return (
                "",
                resource,
                True
            )

        #
        # Caso 4 - Sin script
        #
        return (
            "",
            "",
            False
        )

    def extract_output(self, script):
        """
        Extrae la línea 'output xxx' del DW.
        """
        for line in script.splitlines():
            line = line.strip()
            if line.startswith("output "):
                return line.replace("output ", "").strip()

        return ""


    def count_lines(self, script):
        """
        Cuenta únicamente las líneas con contenido.
        """
        return len([
            line
            for line in script.splitlines()
            if line.strip()
        ])
    
    