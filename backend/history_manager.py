import os
import pandas as pd
from datetime import datetime

HISTORY_PATH = os.path.join(os.path.dirname(__file__), '../data/predictions.csv')

class HistoryManager:
    def __init__(self):
        self.history = self.load_history()

    def load_history(self):
        if os.path.exists(HISTORY_PATH):
            return pd.read_csv(HISTORY_PATH)
        else:
            return pd.DataFrame(columns=['username','datetime','inputs','prediction','probability'])

    def save_history(self):
        self.history.to_csv(HISTORY_PATH, index=False)

    def add_record(self, username, inputs, prediction, probability):
        record = {
            'username': username,
            'datetime': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'inputs': str(inputs),
            'prediction': prediction,
            'probability': probability
        }
        # Convert record to DataFrame and use pd.concat
        self.history = pd.concat([self.history, pd.DataFrame([record])], ignore_index=True)
        self.save_history()

    def get_user_history(self, username):
        return self.history[self.history['username'] == username]

history_manager = HistoryManager()


