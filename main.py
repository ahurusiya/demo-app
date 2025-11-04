from fastapi import FastAPI

app = FastAPI()

@app.get("/siya")
async def get_siya_meaning():
    return {
        "persian": {
            "meaning": "black",
            "script": "سیاه",
            "notes": "Deeply embedded in Persian literature and culture, often symbolizing beauty, mystery, or the night. Frequently used in classical Persian poetry to describe the allure of dark hair or eyes."
        },
        "urdu": {
            "meaning": "black",
            "script": "سیاہ",
            "notes": "Used in various contexts, from everyday language to poetic expressions, maintaining the same connotations as in Persian."
        },
        "phoenician": {
            "meaning": None,
            "notes": "Specific information about the term 'siya' is not readily available in the Phoenician language. The Phoenician language, an ancient Semitic language, has a limited corpus of surviving texts, making it challenging to ascertain the exact meaning or existence of the term within that linguistic context."
        },
        "pahlavi": {
            "meaning": None,
            "notes": "In Pahlavi, the Middle Persian language used during the Sassanian Empire, the term 'siya' does not appear to have a documented meaning related to 'black'. Pahlavi script and language have their own unique vocabulary and etymology, distinct from both earlier Old Persian and later New Persian developments."
        }
    }
