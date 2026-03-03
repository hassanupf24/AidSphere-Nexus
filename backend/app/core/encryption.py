"""
AidSphere Nexus - Data Encryption Module
AES-256 encryption for sensitive data fields (beneficiary PII, etc.).
"""
import base64
import hashlib
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from app.config import get_settings

settings = get_settings()


def _derive_key(encryption_key: str) -> bytes:
    """Derive a Fernet-compatible key from the encryption key string."""
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=b"aidsphere_nexus_salt_v1",  # In production, use per-record salt
        iterations=100_000,
    )
    key = base64.urlsafe_b64encode(kdf.derive(encryption_key.encode()))
    return key


# Initialize Fernet cipher
_fernet = Fernet(_derive_key(settings.ENCRYPTION_KEY))


def encrypt_field(plaintext: str) -> str:
    """Encrypt a sensitive data field."""
    if not plaintext:
        return ""
    return _fernet.encrypt(plaintext.encode()).decode()


def decrypt_field(ciphertext: str) -> str:
    """Decrypt a sensitive data field."""
    if not ciphertext:
        return ""
    return _fernet.decrypt(ciphertext.encode()).decode()


def mask_field(value: str, visible_chars: int = 4) -> str:
    """Mask a sensitive field, showing only the last N characters."""
    if not value or len(value) <= visible_chars:
        return "****"
    return "*" * (len(value) - visible_chars) + value[-visible_chars:]


def hash_for_dedup(value: str) -> str:
    """Create a deterministic hash for deduplication without exposing PII."""
    return hashlib.sha256(
        f"aidsphere:{value.lower().strip()}".encode()
    ).hexdigest()


class DataClassification:
    """Data sensitivity classification and access rules."""

    TIERS = {
        "public": {
            "description": "Aggregated statistics, SDG mappings",
            "encryption_required": False,
            "audit_access": False,
            "masking_required": False,
        },
        "internal": {
            "description": "Project KPIs, timelines, budgets",
            "encryption_required": False,
            "audit_access": False,
            "masking_required": False,
        },
        "sensitive": {
            "description": "Field data, audit logs, user PII",
            "encryption_required": True,
            "audit_access": True,
            "masking_required": False,
        },
        "highly_sensitive": {
            "description": "Beneficiary data, vulnerability scores",
            "encryption_required": True,
            "audit_access": True,
            "masking_required": True,
        },
    }

    @classmethod
    def get_tier(cls, tier_name: str) -> dict:
        return cls.TIERS.get(tier_name, cls.TIERS["internal"])

    @classmethod
    def requires_encryption(cls, tier_name: str) -> bool:
        return cls.get_tier(tier_name).get("encryption_required", False)

    @classmethod
    def requires_audit(cls, tier_name: str) -> bool:
        return cls.get_tier(tier_name).get("audit_access", False)

    @classmethod
    def requires_masking(cls, tier_name: str) -> bool:
        return cls.get_tier(tier_name).get("masking_required", False)
