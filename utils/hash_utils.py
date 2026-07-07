import hashlib


class HashUtils:

    @staticmethod
    def calculate_hash(script: str) -> str:

        if not script:
            return ""

        return hashlib.sha256(
            script.encode("utf-8")
        ).hexdigest()