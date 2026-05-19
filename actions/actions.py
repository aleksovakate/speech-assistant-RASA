# This files contains your custom actions which can be used to run
# custom Python code.
#
# See this guide on how to implement these action:
# https://rasa.com/docs/rasa/custom-actions


# This is a simple example for a custom action which utters "Hello World!"
import json

from typing import Any, Text, Dict, List

from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet


# 1
# custom action for a specific uni
# should check if that uni is in the database
# if yes then it should give informaiton about
#  "study_fields_and_agreements"
#  "study_language"
#  "semester_dates"
class ActionUniInfo(Action):
    def name(self) -> Text:
        return "uni_info"

    def run(self, dispatcher: CollectingDispatcher, tracker: Tracker, domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        university = tracker.get_slot('university')
        study_fields_and_agreements, study_language, semester_dates = self.get_info(university)
        if not study_fields_and_agreements and not study_language and not semester_dates:
            dispatcher.utter_message(
                text="Unfortunately, that university is not a partner with DIT yet. Do you have another university in mind?")
            return []
        if university:
            msg = f"This {university} offers {study_fields_and_agreements} in {study_language} and the semester starts during {semester_dates}."
            dispatcher.utter_message(text=msg)
            return []

    def get_info(self, university):
        with open('data/unis.json', 'r') as f:
            data = json.load(f)
        for k, v in data.items():
            try:
                return v[university]["study_fields_and_agreements"], v[university]["study_language"], v[university]["semester_dates"]
            except KeyError as ignored:
                pass
        return "", "", ""


# ------------------------------

# 2
# custom action for study fields
class ActionStudyFieldUni(Action):
    def name(self) -> Text:
        return "action_study_fields"

    def get_info(self, university):
        with open('data/unis.json', 'r') as f:
            data = json.load(f)
        for k, v in data.items():
            
            try:
                return v[university]["study_fields_and_agreements"]
            except KeyError as ignored:
                pass
        return ""

    def run(self, dispatcher: CollectingDispatcher, tracker: Tracker, domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        uni = tracker.get_slot('university')
       

        if not uni:
            msg = f"Sorry, somthing went wrong, please provide the university in your sentence."
            dispatcher.utter_message(text=msg)
            return []
        uni = uni.strip()
        study_fields = self.get_info(uni)
        print(f'a{uni}a')
        msg = f"Yes, {study_fields} is available in {uni}." if study_fields else f"There is not specific information about any studyfields for university {uni}"
        dispatcher.utter_message(text=msg)

        return []


# ------------------------------
# 3
# custom action for language
class Language(Action):
    def name(self) -> Text:
        return "action_language_general"

    def get_info(self, university):
        with open('data/unis.json', 'r') as f:
            data = json.load(f)
        for k, v in data.items():
            try:
                return v[university]["study_language"]
            except KeyError as ignored:
                pass
        return ""

    def run(self, dispatcher: CollectingDispatcher, tracker: Tracker, domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        uni = tracker.get_slot('university')

        if not uni:
            msg = f"Sorry, somthing went wrong, please provide the university in your sentence."
            dispatcher.utter_message(text=msg)
            return []

        language = self.get_info(uni)

        msg = f"{uni} offers courses in the following laguages {language}"
        dispatcher.utter_message(text=msg)
        return []


# -------------------------------------------------
# 4
# custom action for semster dates + uni
class ActionSemesterDateUni(Action):
    def name(self) -> Text:
        return "action_semester_dates"

    def run(self, dispatcher: CollectingDispatcher, tracker: Tracker, domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        uni = tracker.get_slot('university')

        if not uni:
            msg = f"Sorry, somthing went wrong, please provide the university in your sentence."
            dispatcher.utter_message(text=msg)
            return []

        dates = self.get_info(uni)
        msg = f"The {uni} offers the following semester dates {dates}"
        dispatcher.utter_message(text=msg)
        return []

    def get_info(self, university):
        with open('data/unis.json', 'r') as f:
            data = json.load(f)
        for k, v in data.items():
            try:
                return v[university]["semester_dates"]
            except KeyError as ignored:
                pass
        return ""


# --------------------------------
# 5
# custom action for checking if a country is in the json file
class CountryCheck(Action):
    def name(self) -> Text:
        return "action_check_country"

    def run(self, dispatcher: CollectingDispatcher, tracker: Tracker, domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        country = tracker.get_slot('country')
        yes = self.get_info(country)
        msg = f"Yep, {country} is available for a semster abroad" if yes else f" No, {country} is not available."
        dispatcher.utter_message(text=msg)
        return []
    
    def get_info(self, country):
        with open('data/unis.json', 'r') as f:
            data = json.load(f)
        return country in data.keys()

