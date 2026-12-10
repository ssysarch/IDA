"""Executable architectural sketch, not the published IDA protocol."""
import hashlib
import hmac

class Monitor:
    def __init__(self, key):
        self._key = key
        self.active = False
        self.paused = False
        self.valid = False

    def begin(self, nonce, size):
        if self.active or len(nonce) != 32 or size <= 0:
            raise ValueError('invalid session')
        self.active, self.valid, self.paused = True, True, False
        self.offset, self.size = 0, size
        self.digest = hashlib.sha3_256(b'IDA-demo-v1\0' + nonce)

    def read(self, address, data):
        if not self.active or self.paused or address != self.offset or not data or self.offset + len(data) > self.size:
            self.valid = False
            return
        self.digest.update(data)
        self.offset += len(data)

    def write(self, address, length=1):
        if self.active and address < self.size and address + length > 0:
            self.valid = False

    def interrupt(self):
        if not self.active or self.paused:
            self.valid = False
        self.paused = True

    def resume(self):
        if not self.active or not self.paused:
            self.valid = False
        self.paused = False

    def finish(self):
        ok = self.active and self.valid and not self.paused and self.offset == self.size
        self.active = self.valid = self.paused = False
        return hmac.digest(self._key, self.digest.digest(), 'sha256') if ok else None
