"""Cliente de teste rápido: python client.py "seu prompt aqui" """
import sys
import httpx

def main():
    prompt = " ".join(sys.argv[1:]) or "Explique containers para IA em uma frase."
    r = httpx.post("http://localhost:8000/chat", json={"prompt": prompt}, timeout=120)
    r.raise_for_status()
    print(r.json()["response"])

if __name__ == "__main__":
    main()
