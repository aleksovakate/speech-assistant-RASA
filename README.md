


# Eurus AI  - Speech Assistant 


#### Projectdescription
A Rasa-based conversational AI built to help students at Deggendorf Institute of Technology (DIT) find information about studying abroad. The bot answers questions about partner universities, application requirements, languages, and program details by parsing a structured university database.

Built in 2023, before the wave of LLM-based chatbots — using classical NLP techniques: intent classification, entity extraction, dialogue management, and custom Python actions.

## Context

Assigned as a two-person project at DIT for the Natural Language Processing course taught by Prof. Udo Garmann. 

## What it does

The assistant handles natural-language questions like:

- "Which universities can I go to in Spain?"
- "What are the language requirements for [university]?"
- "Tell me about partner universities in Asia."

It extracts the relevant entity (country, university, language, etc.) from the user's input and looks it up in a structured database of DIT's partner universities, then responds conversationally.

## Technical stack

- **Rasa Open Source 3.1** — intent classification, entity recognition, dialogue management
- **Custom Python actions** (`actions/actions.py`) — query the partner-universities database and format responses
- **Lookup tables** — for large entity sets (countries, university names) too big to enumerate as training examples
- **Test stories** — automated conversation testing via `rasa test`

## Project structure
```
.
├── actions/          # Custom Python actions
├── data/
│   ├── nlu.yml       # Intent and entity training data
│   ├── stories.yml   # Multi-turn dialogue flows
│   ├── rules.yml     # Simple rule-based responses
│   └── unis.json     # Partner-universities database
├── tests/            # Conversation test cases
├── config.yml        # Rasa pipeline configuration
├── domain.yml        # Slots, entities, response templates
├── endpoints.yml     # Action server endpoint config
└── credentials.yml   # Channel configurations
```


## Running locally

Requires Python 3.8+ and ~2 GB free disk space for the Rasa install.

```bash
# 1. Clone the repo
git clone https://github.com/aleksovakate/speech-assistant-RASA.git
cd speech-assistant-RASA

# 2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate         # macOS/Linux
# venv\Scripts\activate          # Windows

# 3. Install Rasa
pip install --upgrade pip
pip install rasa==3.1

# 4. Train the model
rasa train

# 5. In one terminal, start the action server
rasa run actions

# 6. In a second terminal, start the bot
rasa shell
```

## What I built

- Designed and authored all NLU training data: intents, entities, lookup tables
- Wrote the multi-turn dialogue stories and fallback rules
- Implemented the custom Python actions that query the universities database and format structured responses
- Curated the `unis.json` database of DIT partner institutions
- Wrote the conversation test cases

## Limitations and what I'd do differently today

- Built pre-LLM era — a modern version would likely use a retrieval-augmented LLM rather than a hand-written intent/entity pipeline
- No persistent conversation state across sessions
- Limited to English (could be extended with Rasa's multilingual pipelines)
- The `unis.json` database needs periodic manual updating
