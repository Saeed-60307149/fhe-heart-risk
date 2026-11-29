"""Fuzz tests (threat model T9): damaged bytes must give FheInputError, never a crash.

The seed is fixed so a failure can be repeated. FUZZ_ROUNDS raises the number of cases.
A crash inside SEAL (native code) would kill the test process, which also fails the run.
"""
import os
import random

import pytest

from fhe_heart.seal_client import SealClient
from fhe_heart.seal_server import FheInputError, SealServer

ROUNDS = int(os.environ.get("FUZZ_ROUNDS", "150"))
WEIGHTS = [0.5, -0.25, 1.0]


def mutate(rng: random.Random, data: bytes) -> bytes:
    kind = rng.randrange(6)
    buf = bytearray(data)
    if kind == 0:                                   # flip a few bits anywhere
        for _ in range(rng.randint(1, 8)):
            buf[rng.randrange(len(buf))] ^= 1 << rng.randrange(8)
    elif kind == 1:                                 # damage the header
        for _ in range(rng.randint(1, 6)):
            buf[rng.randrange(min(48, len(buf)))] = rng.randrange(256)
    elif kind == 2:                                 # cut short
        del buf[rng.randrange(len(buf)):]
    elif kind == 3:                                 # extra bytes
        buf += rng.randbytes(rng.randint(1, 200))
    elif kind == 4:                                 # overwrite a block
        at = rng.randrange(len(buf))
        buf[at:at + 64] = rng.randbytes(64)
    else:                                           # pure noise
        buf = bytearray(rng.randbytes(rng.randint(0, 2000)))
    return bytes(buf)


def only_clean_errors(action) -> str:
    try:
        action()
        return "accepted"
    except FheInputError:
        return "rejected"


@pytest.fixture(scope="module")
def web_client():
    client = SealClient.create("web_logit")
    return client, client.encrypt_features([0.1, 0.2, 0.3])


def test_fuzz_parameters(web_client):
    client, _ = web_client
    rng = random.Random(1)
    good = client.parms_bytes()
    outcomes = [only_clean_errors(lambda: SealServer(mutate(rng, good), approved_only=True)) for _ in range(ROUNDS)]
    assert "rejected" in outcomes


def test_fuzz_ciphertexts(web_client):
    client, cts = web_client
    rng = random.Random(2)
    server = SealServer(client.parms_bytes())
    outcomes = [only_clean_errors(lambda: server.infer([mutate(rng, cts[0]), cts[1], cts[2]], WEIGHTS, 0.1))
                for _ in range(ROUNDS)]
    assert "rejected" in outcomes
    # the server object still works after all the damaged input
    assert only_clean_errors(lambda: server.infer(cts, WEIGHTS, 0.1)) == "accepted"


def test_fuzz_relinearization_keys():
    client = SealClient.create("web_poly")
    cts = client.encrypt_features([0.1, 0.2, 0.3])
    keys = client.relin_keys_bytes()
    rng = random.Random(3)
    server = SealServer(client.parms_bytes())
    poly = [0.5, 0.15, 0.0, -0.0015]
    outcomes = [only_clean_errors(lambda: server.infer(cts, WEIGHTS, 0.1, poly, mutate(rng, keys)))
                for _ in range(max(20, ROUNDS // 4))]
    assert "rejected" in outcomes
