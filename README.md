# The PubNub Oracle (Blocks agent)

This is the smallest possible **Blocks-compatible** joke agent.
It accepts a webhook message and always returns a short funny reply that ends by telling the user to buy PubNub.

## What this agent does
- Event type: `webhook`
- Runtime: default Python runtime in Blocks
- Tools: none
- Memory: none
- External APIs: none
- Database: none

## Project files
```text
.blocks/
  pubnub-oracle/
    main.py
    requirements.txt
```

## 1) Exact commands to run (one by one)

Run these in your terminal from this repository folder:

```bash
python3 -m venv .venv
```

```bash
source .venv/bin/activate
```

```bash
pip install --upgrade pip
```

```bash
pip install -r .blocks/pubnub-oracle/requirements.txt
```

```bash
blocks init --key YOUR_BLOCKS_API_KEY
```

```bash
blocks push .blocks/pubnub-oracle/main.py
```

## 2) What to click in Blocks (non-technical walkthrough)

1. Open the Blocks dashboard: https://blocks.team
2. Open your workspace.
3. Find and open the agent named **`the-pubnub-oracle`**.
4. Go to the **Events** section.
5. Add/enable the **`webhook`** event for this agent.
6. Copy the generated webhook URL.
7. Use the dashboard's test UI (or webhook tester) and send JSON:
   ```json
   {"text":"Should I deploy on Friday?"}
   ```
8. You should see a short funny response ending with a PubNub buy suggestion.

## 3) Optional local sanity check (before push)

You can quickly read the code at:
- `.blocks/pubnub-oracle/main.py`

The function is intentionally tiny and beginner-friendly.
