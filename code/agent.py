import os
import pandas as pd
import numpy as np


class NotificationRouterAgent:

    def __init__(self):

        self.dataset_path = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..", "dataset")
        )

        self.messages = None
        self.users = None
        self.groups = None
        self.group_members = None
        self.business_accounts = None
        self.user_business_history = None
        self.message_history = None
        self.message_events = None
        self.images = None
        self.voice_notes = None
        self.daily_notification_summary = None

    # ==========================================================
    # DATA LOADING
    # ==========================================================

    def load_data(self):

        self.messages = pd.read_csv(
            os.path.join(self.dataset_path, "messages.csv")
        )

        self.users = pd.read_csv(
            os.path.join(self.dataset_path, "users.csv")
        )

        self.groups = pd.read_csv(
            os.path.join(self.dataset_path, "groups.csv")
        )

        self.group_members = pd.read_csv(
            os.path.join(self.dataset_path, "group_members.csv")
        )

        self.business_accounts = pd.read_csv(
            os.path.join(self.dataset_path, "business_accounts.csv")
        )

        self.user_business_history = pd.read_csv(
            os.path.join(self.dataset_path, "user_business_history.csv")
        )

        self.message_history = pd.read_csv(
            os.path.join(self.dataset_path, "message_history.csv")
        )

        self.message_events = pd.read_csv(
            os.path.join(self.dataset_path, "message_events.csv")
        )

        self.images = pd.read_csv(
            os.path.join(self.dataset_path, "images.csv")
        )

        self.voice_notes = pd.read_csv(
            os.path.join(self.dataset_path, "voice_notes.csv")
        )

        self.daily_notification_summary = pd.read_csv(
            os.path.join(
                self.dataset_path,
                "daily_notification_summary.csv"
            )
        )

    # ==========================================================
    # LOOKUP FUNCTIONS
    # ==========================================================

    def get_user(self, user_id):

        rows = self.users[
            self.users["user_id"] == user_id
        ]

        if rows.empty:
            return None

        return rows.iloc[0]

    def get_group(self, group_id):

        if pd.isna(group_id):
            return None

        rows = self.groups[
            self.groups["group_id"] == group_id
        ]

        if rows.empty:
            return None

        return rows.iloc[0]

    def get_business(self, business_id):

        if pd.isna(business_id):
            return None

        rows = self.business_accounts[
            self.business_accounts["business_id"] == business_id
        ]

        if rows.empty:
            return None

        return rows.iloc[0]

    def get_user_history(self, user_id):

        return self.message_history[
            self.message_history["user_id"] == user_id
        ]

    def get_user_events(self, user_id):

        return self.message_events[
            self.message_events["user_id"] == user_id
        ]

    def get_business_history(self, user_id, business_id):

        if pd.isna(business_id):
            return pd.DataFrame()

        return self.user_business_history[
            (self.user_business_history["user_id"] == user_id)
            &
            (self.user_business_history["business_id"] == business_id)
        ]

    # ==========================================================
    # MESSAGE UNDERSTANDING
    # ==========================================================

    def understand_message(self, message):

        text = ""

        if pd.notna(message["message_text"]):
            text = str(message["message_text"]).lower()

        return {

            "message_id": message["message_id"],

            "user_id": message["user_id"],

            "conversation_type": message["conversation_type"],

            "group_id": message["group_id"],

            "business_id": message["business_id"],

            "sender_user_id": message["sender_user_id"],

            "created_at": message["created_at"],

            "text": text,

            "forwarded_count": int(
                message["forwarded_count"]
            ),

            "media_type": message["media_type"],

            "media_id": message["media_id"]

        }

    # ==========================================================
    # CONTEXT RETRIEVAL
    # ==========================================================

    def retrieve_context(self, msg):

        context = {}

        context["user"] = self.get_user(
            msg["user_id"]
        )

        context["group"] = self.get_group(
            msg["group_id"]
        )

        context["business"] = self.get_business(
            msg["business_id"]
        )

        context["history"] = self.get_user_history(
            msg["user_id"]
        )

        context["events"] = self.get_user_events(
            msg["user_id"]
        )

        context["business_history"] = self.get_business_history(
            msg["user_id"],
            msg["business_id"]
        )

        return context
    
        # ==========================================================
    # CLASSIFICATION ENGINE
    # ==========================================================

    def classify_message(self, msg, context):

        text = msg["text"]

        business = context["business"]
        group = context["group"]

        scam_keywords = [
            "lottery", "winner", "claim", "kyc",
            "click here", "verify account",
            "free money", "gift card",
            "prize", "bitcoin", "crypto"
        ]

        payment_keywords = [
            "payment", "upi", "invoice",
            "bill", "credited", "debited",
            "refund", "transaction",
            "bank", "due", "salary"
        ]

        urgent_keywords = [
            "urgent", "emergency",
            "asap", "important",
            "otp", "immediately",
            "call me", "help",
            "critical"
        ]

        event_keywords = [
            "meeting", "seminar",
            "webinar", "event",
            "invite", "invitation",
            "schedule", "tomorrow",
            "today"
        ]

        promotion_keywords = [
            "offer", "discount",
            "sale", "cashback",
            "coupon", "buy now",
            "shop now"
        ]

        greeting_keywords = [
            "happy birthday",
            "happy anniversary",
            "congratulations",
            "good morning",
            "good night",
            "hello",
            "hi"
        ]

        if any(k in text for k in scam_keywords):
            return "scam"

        if any(k in text for k in payment_keywords):
            return "payment"

        if any(k in text for k in urgent_keywords):
            return "urgent"

        if any(k in text for k in event_keywords):
            return "event"

        if any(k in text for k in promotion_keywords):
            return "promotion"

        if any(k in text for k in greeting_keywords):
            return "greeting"

        if msg["forwarded_count"] >= 5:
            return "forward"

        if business is not None:
            return "business_update"

        if group is not None:
            return "personal"

        if msg["conversation_type"] == "personal":
            return "personal"

        return "unknown"


    # ==========================================================
    # DECISION ENGINE
    # ==========================================================

    def decide_action(self, message_type, context):

        if message_type in [
            "urgent",
            "payment"
        ]:
            return "notify"

        if message_type == "scam":
            return "mute"

        if message_type == "forward":
            return "digest"

        if message_type in [
            "promotion",
            "business_update",
            "event",
            "greeting",
            "personal"
        ]:
            return "digest"

        return "digest"


    # ==========================================================
    # REASON GENERATOR
    # ==========================================================

    def generate_reason(self, message_type, context):

        reasons = {

            "urgent":
                "Urgent message requiring immediate attention.",

            "payment":
                "Payment or financial activity detected.",

            "event":
                "Upcoming event or meeting.",

            "promotion":
                "Promotional content detected.",

            "business_update":
                "Verified business communication.",

            "personal":
                "Personal conversation.",

            "forward":
                "Highly forwarded content.",

            "greeting":
                "Greeting message.",

            "scam":
                "Possible scam or phishing attempt.",

            "unknown":
                "General message."

        }

        return reasons.get(
            message_type,
            "General message."
        )


    # ==========================================================
    # CONFIDENCE
    # ==========================================================

    def calculate_confidence(
        self,
        message_type,
        context
    ):

        confidence = {

            "urgent":0.98,
            "payment":0.96,
            "scam":0.99,
            "event":0.87,
            "promotion":0.78,
            "business_update":0.85,
            "forward":0.74,
            "personal":0.81,
            "greeting":0.80,
            "unknown":0.60

        }

        score = confidence.get(
            message_type,
            0.60
        )

        if context["business"] is not None:
            score += 0.02

        if len(context["history"]) > 20:
            score += 0.01

        return round(
            min(score,0.99),
            2
        )
        
        # ==========================================================
    # EVIDENCE RETRIEVAL
    # ==========================================================

    def find_evidence(self, msg):

        history = self.get_user_history(msg["user_id"])

        if history.empty:
            return ""

        text = msg["text"]

        evidence = []

        for _, row in history.iterrows():

            history_text = str(row.get("message_text", "")).lower()

            if len(history_text) == 0:
                continue

            common = 0

            for word in text.split():

                if len(word) > 4 and word in history_text:
                    common += 1

            if common >= 2:
                evidence.append(str(row["message_id"]))

            if len(evidence) == 3:
                break

        return ",".join(evidence)


    # ==========================================================
    # MEDIA ANALYSIS
    # ==========================================================

    def analyze_media(self, msg):

        if pd.isna(msg["media_type"]):
            return None

        media = str(msg["media_type"]).lower()

        if media == "image":
            return "image"

        if media == "voice":
            return "voice"

        return media


    # ==========================================================
    # MAIN PIPELINE
    # ==========================================================

    def process_message(self, message):

        msg = self.understand_message(message)

        context = self.retrieve_context(msg)

        media = self.analyze_media(msg)

        message_type = self.classify_message(
            msg,
            context
        )

        action = self.decide_action(
            message_type,
            context
        )

        reason = self.generate_reason(
            message_type,
            context
        )

        if media == "image":
            reason += " Contains image."

        elif media == "voice":
            reason += " Contains voice note."

        confidence = self.calculate_confidence(
            message_type,
            context
        )

        evidence = self.find_evidence(msg)

        return {

            "message_id":
                msg["message_id"],

            "action":
                action,

            "message_type":
                message_type,

            "reason":
                reason,

            "confidence":
                confidence,

            "evidence_message_ids":
                evidence

        }


    # ==========================================================
    # PROCESS COMPLETE DATASET
    # ==========================================================

    def run(self):

        results = []

        for _, message in self.messages.iterrows():

            results.append(
                self.process_message(message)
            )

        return pd.DataFrame(results)