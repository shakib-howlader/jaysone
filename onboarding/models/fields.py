from django.db import models
from onboarding.utils.encryption import encrypt, decrypt

class EncryptTextField(models.TextField):
    """
    Transparently encrypts and decrypts text data stored in the database.
    """

    def get_prep_value(self, value):
        return encrypt(value)
    
    def from_db_value(self, value, expression, connection):
        return decrypt(value)
    
    def to_python(self, value):
        return decrypt(value)