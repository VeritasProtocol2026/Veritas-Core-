"""
Veritas Protocol Core v1.0
Decentralized Transaction Verification Engine
(c) 2026 Veritas Protocol. All rights reserved.

Это ядро протокола Veritas. Оно проверяет транзакции на лету,
используя криптографический хэш и базовую эвристику.
"""

import hashlib
import time

# ---------- НАСТРОЙКИ ----------
# Адрес протокола для сбора комиссий (твой кошелёк)
VERITAS_FEE_ADDRESS = "0xd0f99b3aBd75A5B47412DdbDf0bc64e008fe4950"
VERITAS_FEE_PERCENT = 0.01  # 0.01%

# Демо-список "чистых" адресов (в реальности — ZK-Proof и нейросеть)
TRUSTED_ADDRESSES = {
    "0xABC123...": "Verified Liquidity Provider",
    "0xDEF456...": "Whitelisted Partner",
}

# Демо-список "грязных" адресов (в реальности — динамическая база)
BLOCKED_ADDRESSES = {
    "0xHACK01...": "Flagged: Lazarus Group (April 2026)",
    "0xFAKE02...": "Flagged: Bisq v1 Exploiter",
}

# ---------- ЯДРО ПРОВЕРКИ ----------
def verify_transaction(sender: str, receiver: str, amount_usd: float) -> dict:
    """
    Главный метод проверки транзакции.
    Возвращает словарь с результатом и причиной.
    """
    start_time = time.time()

    # 1. Проверка на блокировку
    if sender in BLOCKED_ADDRESSES:
        return {
            "status": "BLOCKED",
            "reason": f"Sender is flagged: {BLOCKED_ADDRESSES[sender]}",
            "verification_time_ms": round((time.time() - start_time) * 1000, 2),
            "protocol_fee_usd": 0.0,
        }
    if receiver in BLOCKED_ADDRESSES:
        return {
            "status": "BLOCKED",
            "reason": f"Receiver is flagged: {BLOCKED_ADDRESSES[receiver]}",
            "verification_time_ms": round((time.time() - start_time) * 1000, 2),
            "protocol_fee_usd": 0.0,
        }

    # 2. Создание криптографической "печати достоверности"
    # В реальности это ZK-SNARKs proof, здесь — хэш для демонстрации
    raw_data = f"{sender}{receiver}{amount_usd}{time.time()}"
    seal = hashlib.sha256(raw_data.encode()).hexdigest()

    # 3. Расчёт комиссии
    fee = round(amount_usd * (VERITAS_FEE_PERCENT / 100), 4)

    # 4. Успешная проверка
    verification_time = round((time.time() - start_time) * 1000, 2)
    return {
        "status": "APPROVED",
        "seal": seal,
        "verification_time_ms": verification_time,
        "protocol_fee_usd": fee,
        "fee_address": VERITAS_FEE_ADDRESS,
    }


# ---------- ТЕСТОВЫЙ ЗАПУСК ----------
if __name__ == "__main__":
    print("=" * 50)
    print("VERITAS PROTOCOL CORE — DEMO")
    print("=" * 50)

    # Тест 1: Чистая транзакция
    print("\n[TEST 1] Clean transaction...")
    result = verify_transaction(
        sender="0xUserA123...",
        receiver="0xUserB456...",
        amount_usd=1000.0,
    )
    for key, value in result.items():
        print(f"  {key}: {value}")

    # Тест 2: Блокировка хакера
    print("\n[TEST 2] Blocked hacker...")
    result = verify_transaction(
        sender="0xHACK01...",
        receiver="0xUserB456...",
        amount_usd=5000.0,
    )
    for key, value in result.items():
        print(f"  {key}: {value}")

    # Тест 3: Быстрая проверка времени
    print("\n[TEST 3] Speed test (1000 iterations)...")
    start = time.time()
    for _ in range(1000):
        verify_transaction("0xA", "0xB", 100.0)
    elapsed = round((time.time() - start) * 1000, 2)
    print(f"  1000 verifications in {elapsed} ms")
    print(f"  Average per verification: {round(elapsed / 1000, 4)} ms")
    print("\n" + "=" * 50)
    print("VERITAS CORE: READY FOR INTEGRATION")
    print("=" * 50)
