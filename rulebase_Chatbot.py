def rule_based_chatbot():
    print("====================================================")
    print("   DECODELABS LOGIC ENGINE: INITIALIZED (BATCH 2026) ")
    print("====================================================")
    print("Bot: Hello! I am your deterministic guardrail system.")
    print("     Type 'exit', 'quit', or 'bye' to shut down safely.\n")

    # Predefined responses mapped using a dictionary for cleaner intent handling
    intent_map = {
        'hello': "Bot: Greetings! System is fully functional. How can I help you navigate today?",
        'hi': "Bot: Greetings! System is fully functional. How can I help you navigate today?",
        'hey': "Bot: Greetings! System is fully functional. How can I help you navigate today?",
        'what is your purpose?': "Bot: I act as a rule-based AI guardrail to filter outputs and ensure 100% safety.",
        'help': "Bot: Supported commands: 'hi', 'what is your purpose?', 'help', 'exit'."
    }

    # Continuous digital loop simulating human interaction
    while True:
        # PHASE 1: INPUT & SANITIZATION (Normalization Process)
        raw_input = input('You: ')
        clean_input = raw_input.lower().strip()

        # PHASE 2 & 3: PROCESS (Logic Skeleton) & OUTPUT (Feedback Loop)
        # Handle Exit Commands first to manage loop termination safely
        if clean_input in ['exit', 'quit', 'bye', 'goodbye']:
            print("Bot: Terminating control loop. Operational compliance maintained. Goodbye!")
            break

        # Intent Matching via Dictionary Lookup
        elif clean_input in intent_map:
            print(intent_map[clean_input])

        # Fallback/Catch-all Option for Undefined Inputs (Deterministic margin filter)
        else:
            print("Bot: Intent unrecognized. Input dropped out of safety margins. Please rephrase.")

if __name__ == "__main__":
    rule_based_chatbot()