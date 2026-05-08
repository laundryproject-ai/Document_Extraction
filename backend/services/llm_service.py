import json
import re

class LLMService:
    def extract_data(self, text: str, template: dict) -> dict:
        result = {}

        for field in template.keys():
            result[field] = "Not found"

        lines = text.splitlines()

        for line in lines:
            lower = line.lower()

            if "name" in result and "name" in lower:
                result["name"] = line.split(":")[-1].strip()

            if "dob" in result and ("dob" in lower or "date of birth" in lower):
                result["dob"] = line.split(":")[-1].strip()

            if "aadhaar_number" in result:
                match = re.search(r"\d{4}\s\d{4}\s\d{4}", line)
                if match:
                    result["aadhaar_number"] = match.group()

            if "total_amount" in result and ("total" in lower or "amount" in lower):
                result["total_amount"] = line.split(":")[-1].strip()

            if "invoice_number" in result and "invoice" in lower:
                result["invoice_number"] = line.split(":")[-1].strip()

        result["raw_text"] = text
        return result