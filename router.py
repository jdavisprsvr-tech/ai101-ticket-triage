from tickets import load_tickets
import string


def text_to_word_set(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    return set(text.split())


def route_ticket(text):
    words = text_to_word_set(text)

    billing_keywords = {
        "refund", "payment", "invoice",
        "discount", "credit", "purchase"
    }

    checkout_keywords = {"checkout", "downgrade"}
    account_keywords = {"signin", "login", "password"}

    code_issue_keywords = {
        "invalid", "receiving", "coming",
        "twofactor", "signin"
    }

    has_billing = bool(billing_keywords & words)
    has_checkout = bool(checkout_keywords & words)
    has_account = bool(account_keywords & words)

    has_code_issue = (
        "code" in words
        and bool(code_issue_keywords & words)
    )

    # Route to billing if billing or checkout keywords are present
    # and no account authentication keywords are present.
    # Supported by training tickets T005, T011, and T022.
    if (has_billing or has_checkout) and not has_account:
        return "billing"

    # Billing comes first because T005 concerns a discount code
    # at checkout rather than an account authentication issue.
    # Account code issues are supported by T020, T041, and T062.
    if has_code_issue and not (has_billing or has_checkout):
        return "account"

    return "other"

def accuracy(predict, tickets):
    correct = 0
    total = len(tickets)

    for ticket in tickets:
        predicted = predict(ticket["text"])
        expected = ticket["category"]

        if predicted == expected:
            correct += 1

    return correct / total if total > 0 else 0.0


if __name__ == "__main__":
    training_tickets = load_tickets("train")

    for ticket in training_tickets:
        if ticket["id"] in {"T005", "T011", "T022", "T020"}:
            prediction = route_ticket(ticket["text"])

            print(f"Ticket: {ticket['id']}")
            print(f"Expected: {ticket['category']}")
            print(f"Predicted: {prediction}")
            print()