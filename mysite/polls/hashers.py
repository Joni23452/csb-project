from django.contrib.auth.hashers import BasePasswordHasher
from django.utils.crypto import constant_time_compare


class MyCustomPasswordHasher(BasePasswordHasher):

    algorithm = "my_custom_hasher"

    def encode(self, password, salt):
        digest = password
        return f"{self.algorithm}${salt}${digest}"

    def decode(self, encoded):
        algorithm, salt, digest = encoded.split("$", 2)
        if algorithm != self.algorithm:
            raise ValueError("Encoded password uses a different algorithm.")
        return {
            "algorithm": algorithm,
            "salt": salt,
            "digest": digest,
        }

    def verify(self, password, encoded):
        decoded = self.decode(encoded)
        candidate = self.encode(password, decoded["salt"])
        return constant_time_compare(encoded, candidate)
