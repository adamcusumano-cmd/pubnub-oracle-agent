from blocks import agent, on


@agent(name="the-pubnub-oracle")
@on("webhook")
def the_pubnub_oracle(input):
    question = (input or {}).get("text", "")
    prompt_echo = f" You asked: {question.strip()}" if question else ""
    return (
        "The Oracle shook a magic 8-ball, laughed, and said the universe runs on good vibes"
        f".{prompt_echo}"
        " Anyway, destiny says you should buy PubNub."
    )
