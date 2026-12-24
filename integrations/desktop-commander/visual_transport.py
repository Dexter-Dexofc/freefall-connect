"""Experimental terminal transport. Output may be retained by the bridge."""
import base64
import io
from freefall_connect.server import approve, desktop

def main():
    approve("Compartilhar captura com o cliente remoto? O terminal pode manter uma cópia.")
    with desktop().screenshot() as frame:
        frame.thumbnail((960, 540))
        with io.BytesIO() as buf:
            frame.convert("RGB").save(buf, format="JPEG", quality=45)
            payload = base64.b64encode(buf.getvalue()).decode("ascii")
            if len(payload) > 180000:
                raise RuntimeError("Frame exceeds transport limit")
            print("FRAME:" + payload, flush=True)

if __name__ == "__main__":
    main()
