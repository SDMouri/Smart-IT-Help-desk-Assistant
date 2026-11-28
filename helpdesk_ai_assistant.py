
import json

NOT_FOUND_MESSAGE = "I could not find a verified answer. Please contact the IT service desk."

FAQ = [
    {
        "keyword": "locked account",
        "triggers": ["locked account", "account locked", "locked out", "unlock"],
        "guidance": "Use the approved account unlock process or contact the IT service desk. "
                    "Do not share passwords or one-time codes."
    },
    {
        "keyword": "password reset",
        "triggers": ["password reset", "reset password", "reset my password", "forgot", "password"],
        "guidance": "Use the company password reset portal. Never share your password with anyone."
    },
    {
        "keyword": "wifi internet",
        "triggers": ["wifi", "wi-fi", "internet", "wifi internet"],
        "guidance": "Check whether Wi-Fi is enabled, reconnect to the approved network, and restart "
                    "the network adapter. Contact IT if the issue continues."
    },
    {
        "keyword": "software access",
        "triggers": ["software access", "access request", "need access", "access to"],
        "guidance": "Raise an access request through the approved company service desk and include "
                    "the business reason."
    },
    {
        "keyword": "laptop overheating",
        "triggers": ["laptop overheating", "overheating", "overheat", "too hot"],
        "guidance": "Save your work, close unnecessary applications, keep ventilation areas clear and "
                    "contact IT support if overheating continues."
    },
]


def find_faq_answer(question):
    q = question.lower()

    for entry in FAQ:
        for trigger in entry["triggers"]:
            if trigger in q:
                return entry["guidance"]

    return None


def answer_question(question):
    return find_faq_answer(question) or NOT_FOUND_MESSAGE


def handle_json_request(json_text):
    request = json.loads(json_text)

    print("employee_id:", request["employee_id"])
    print("department :", request["department"])
    print("question   :", request["question"])

    category = classify_issue(request["question"])
    action = find_faq_answer(request["question"]) or NOT_FOUND_MESSAGE

    response = {
        "employee_id": request["employee_id"],
        "detected_category": category,
        "suggested_action": action,
    }

    return json.dumps(response, indent=4)


CATEGORY_KEYWORDS = [
    ("Network", ["wifi", "wi-fi", "internet", "network", "vpn", "lan", "connection"]),
    ("Access", ["password", "login", "log in", "locked", "access", "permission", "account", "unlock"]),
    ("Hardware", ["laptop", "overheat", "keyboard", "mouse", "printer", "screen", "monitor", "battery"]),
    ("Software", ["software", "install", "application", "app ", "excel", "outlook", "update", "licence", "license", "crash"]),
]


def classify_issue(question):
    q = question.lower() + " "

    for category, words in CATEGORY_KEYWORDS:
        if any(word in q for word in words):
            return category

    return "Unknown"


def helpdesk_agent(question):
    category = classify_issue(question)
    guidance = find_faq_answer(question)

    if guidance:
        result = {
            "category": category,
            "action": guidance,
            "status": "answered"
        }
    else:
        result = {
            "category": category,
            "action": "Please contact the IT service desk.",
            "status": "escalated"
        }

    return json.dumps(result, indent=4)


EXPLANATIONS = """
WHY RETRIEVING AN APPROVED ANSWER IS SAFER THAN INVENTING ONE
- Answers come from IT-approved guidance.
- Retrieval avoids generating unverified instructions.
- Unmatched questions are escalated instead of guessing.
- Responses are consistent and auditable.
(This is keyword retrieval, not a full embedding-based RAG system.)

RULE-BASED vs GENUINE LLM-POWERED AGENT
Rule-based automation:
- Keyword classification
- FAQ lookup
- If/else decision
- Fixed JSON output

A genuine LLM agent may additionally require:
- LLM for natural language understanding
- Embeddings and vector database for semantic retrieval
- Tools and APIs for external actions
- Access controls and human approval
- Guardrails and output validation
- Conversation memory
- Logging and monitoring
"""


def main():
    print("=== D1: JSON ticket request ===")

    request_json = """{
        "employee_id": 101,
        "department": "HR",
        "question": "My laptop is connected to Wi-Fi but internet is not working"
    }"""

    print(handle_json_request(request_json))

    print("\n=== D2: FAQ retrieval ===")

    try:
        question = input("Ask an IT question: ")
    except EOFError:
        question = "My laptop is overheating"
        print("(no input available - using demo question:", question + ")")

    print(answer_question(question))

    print("\n=== D3: Rule-based agent demo ===")

    for q in [
        "My laptop is connected to Wi-Fi but internet is not working",
        "I forgot my password",
        "Please unlock, I am locked out of my account",
        "My printer shows a paper jam"
    ]:
        print("Q:", q)
        print(helpdesk_agent(q))

    print(EXPLANATIONS)


if __name__ == "__main__":
    main()
