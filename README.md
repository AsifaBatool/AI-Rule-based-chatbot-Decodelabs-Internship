# Rule-Based Chatbot

A simple Python rule-based chatbot built for the DecodeLabs internship project.

## Overview

This chatbot is a deterministic logic engine that responds to a small set of predefined user inputs. It demonstrates fundamental rule-based intent handling, input normalization, and graceful loop termination.

## Features

- Recognizes greetings like `hello`, `hi`, and `hey`
- Replies to a purpose query with a rule-based safety explanation
- Provides a `help` command outlining available interactions
- Gracefully exits on `exit`, `quit`, `bye`, or `goodbye`
- Uses normalized lowercase input for consistent matching
- Returns a safe fallback message for unsupported input

## Usage

Run the chatbot with Python:

```bash
python3 rulebase_Chatbot.py
```

Then interact with the bot using one of the supported commands.

## Supported Inputs

- `hello`
- `hi`
- `hey`
- `what is your purpose?`
- `help`
- `exit`
- `quit`
- `bye`
- `goodbye`

## Notes

This project is intended as a rule-based chatbot prototype, not an AI model. It uses a static dictionary to map exact input phrases to responses.
