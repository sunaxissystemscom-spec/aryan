from .length import LengthCheckValidator
from .character import CharacterCheckValidator
from .blacklist import BlacklistCheckValidator

VALIDATORS=[LengthCheckValidator(),CharacterCheckValidator(),BlacklistCheckValidator()]

def run_validators(password):
    for v in VALIDATORS:
        err=v.validate(password)
        if err:
            return err
