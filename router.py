from tickets import load_tickets
import string


billing_keywords = {
    "invoice", "payment", "refund", "discount",
    "credit", "purchase"
}

checkout_keywords = {
    "checkout", "subscription", "downgrade", "upgrade"
}

account_keywords = {
    "account", "login", "signin", "password", "twofactor"
}

code_issue_keywords = {
    "invalid", "receiving", "coming", "lost",
    "not", "cant"
}


def text_to_word_set(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    return set(text.split())


def route_with_trace(text):
    trace = []
    words = text_to_word_set(text)

    # Base facts
    has_billing = bool(billing_keywords & words)
    has_checkout = bool(checkout_keywords & words)
    has_account = bool(account_keywords & words)

    has_code_issue = (
        "code" in words
        and bool(code_issue_keywords & words)
    )

    has_payment = bool({"payment", "pymt"} & words)
    has_failure = "failed" in words

    has_missing_funds = (
        "$" in text
        and "left" in words
        and bool({"account", "acct"} & words)
    )

    # Intermediate fact
    is_failed_payment_with_missing_funds = False

    # Rule 1: Detect failed payment with missing funds.
    # Supported by training ticket T007.
    if has_payment and has_failure and has_missing_funds:
        is_failed_payment_with_missing_funds = True
        trace.append("detect_failed_payment_with_missing_funds")

    # Rule 2: Route the intermediate fact to billing.
    if is_failed_payment_with_missing_funds:
        trace.append("route_failed_payment_to_billing")
        return "billing", trace

    # Route to billing if billing or checkout keywords are present
    # and no account authentication keywords are present.
    # Supported by training tickets T005, T011, and T022.
    if (has_billing or has_checkout) and not has_account:
        trace.append("billing_rule")
        return "billing", trace

    # Billing comes first because T005 concerns a discount code
    # at checkout rather than an account authentication issue.
    # Supported by training tickets T020, T041, and T062.
    if has_code_issue and not (has_billing or has_checkout):
        trace.append("account_code_issue_rule")
        return "account", trace

    # Default category
    trace.append("default_rule")
    return "other", trace


def route_ticket(text):
    category, _ = route_with_trace(text)
    return category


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
        if ticket["id"] in {"T005", "T007", "T011", "T022", "T020"}:
            category, trace = route_with_trace(ticket["text"])

            print(f"Ticket: {ticket['id']}")
            print(f"Text: {ticket['text']}")
            print(f"Expected: {ticket['category']}")
            print(f"Predicted: {category}")
            print(f"Trace: {trace}")
            print()