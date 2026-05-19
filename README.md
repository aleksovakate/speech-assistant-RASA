#### Aleksova, Katerina 22109556 

#### Loh, Cassandra Qiao Ying, 22111214



# Eurus AI  - Speech Assistant 

#### Link to Git Repo: [https://mygit.th-deg.de/ka21556/speech-assistant.git]


#### Projectdescription
We implemented a Rasa Open Source framework to create a speech assistant which helps students at DIT find more information about doing a semster abroad. 

#### Installation
1. Download the file project2_speech_assistant.zip and extract it
2. Create a virtual environment In Command Prompt (CMD)by using using the following command: 
```zsh
python3 -m venv venv
```
3. Activate the virtual environment
4. Install rasa After activated the virtual environment, user is required to install rasa. In order to have a faster installation, user is recommended to have latest pip installed. User can upgrade pip by using the following command:
```zsh
-m pip install --upgrade pip
```
To install rasa, type in the command line shown below.
```zsh
python -m pip install rasa==3.1 
```

#### Basic Usage
1. After the model is trained, Rasa activates the virtual environment and directs to the location of the assistant system files when it runs actions in a new CMD. Type Rasa run action. Example is shown below
```
(venv) ...\Rasa Projects\project2_speech_assistant>rasa run actions
```
2. Start the chatbot In a new CMD, activates the virtual environment and directs to where the assistant system files located. First type rasa train to train the model on your machine and then type rasa shell to start chatting with our Eurus AI. Example is shown below.
```
(venv) ...\Rasa Projects\project2_speech_assistant>rasa train
(venv) ...\Rasa Projects\project2_speech_assistant>rasa shell
```
#### Implementation
In the data folder of our code we wrote the training data for the model. In there we also store our json file that contians the data for our project which are the partner univerisites.

In the nlu.yml we have the possible things the user can ask our model. The larger data is stored in lookup tables like countries, univeristies, etc.

In the stories.yml we have the conversation patterns between our model and the user. We also wrote some custom actions which help us answer specific questions where we extract the key - value pairs of our json file depending on what the user asked our bot. 

For more clear understanding of what each part of the code does we provided comments. 

#### Work Done

The project was a mutual collaboration, everyone had an equal part in contributing to all taks of the project 
