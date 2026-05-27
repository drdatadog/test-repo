"""Legacy user management module - intentionally uses outdated patterns."""

import os
import json
import time
from datetime import datetime


class UserManager:
    def __init__(self, db_path):
        self.db_path = db_path
        self.users = []
        self.load()

    def load(self):
        if os.path.exists(self.db_path):
            f = open(self.db_path, "r")
            data = f.read()
            f.close()
            self.users = json.loads(data)
        else:
            self.users = []

    def save(self):
        f = open(self.db_path, "w")
        f.write(json.dumps(self.users))
        f.close()

    def add_user(self, name, email, age):
        user = {
            "name": name,
            "email": email,
            "age": age,
            "created_at": time.time(),
        }
        self.users.append(user)
        self.save()
        return user

    def find_user(self, name):
        for user in self.users:
            if user["name"] == name:
                return user
        return None

    def delete_user(self, name):
        for i, user in enumerate(self.users):
            if user["name"] == name:
                del self.users[i]
                self.save()
                return True
        return False

    def get_adults(self):
        result = []
        for user in self.users:
            if user["age"] >= 18:
                result.append(user)
        return result

    def format_user_info(self, user):
        dt = datetime.fromtimestamp(user["created_at"])
        return "Name: " + user["name"] + ", Email: " + user["email"] + ", Age: " + str(user["age"]) + ", Created: " + dt.isoformat()

    def count_by_age_range(self, min_age, max_age):
        count = 0
        for user in self.users:
            if user["age"] >= min_age and user["age"] <= max_age:
                count = count + 1
        return count

    def import_csv(self, csv_path):
        f = open(csv_path, "r")
        lines = f.readlines()
        f.close()
        for line in lines[1:]:
            parts = line.strip().split(",")
            if len(parts) >= 3:
                try:
                    age = int(parts[2])
                except:
                    age = 0
                self.add_user(parts[0], parts[1], age)


def merge_users(*managers):
    all_users = []
    for mgr in managers:
        for u in mgr.users:
            all_users.append(u)
    return all_users


def legacy_file_processor(filepath):
    """Legacy file reading."""
    f = open(filepath, "r")
    content = f.read()
    f.close()
    return content.upper()
