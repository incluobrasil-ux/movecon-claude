"""Consulta pública da tabela FIPE (veiculos.fipe.org.br), sem login, com cache em disco e pausa entre pedidos.
Uso como módulo: from fipe import Fipe; f = Fipe(pasta_cache)."""
import hashlib, json, os, time, urllib.parse, urllib.request

BASE = "https://veiculos.fipe.org.br/api/veiculos/"


class Fipe:
    def __init__(self, cache, pausa=2.0):
        self.cache, self.pausa, self.ultimo = cache, pausa, 0.0
        os.makedirs(cache, exist_ok=True)

    def post(self, metodo, **dados):
        chave = metodo + "_" + "_".join(f"{k}-{dados[k]}" for k in sorted(dados))
        arq = os.path.join(self.cache, metodo[9:] + "_" + hashlib.md5(chave.encode()).hexdigest()[:12] + ".json")
        if os.path.exists(arq):
            return json.load(open(arq, encoding="utf-8"))["resposta"]
        espera = self.pausa - (time.time() - self.ultimo)
        if espera > 0:
            time.sleep(espera)
        req = urllib.request.Request(BASE + metodo, data=urllib.parse.urlencode(dados).encode(), method="POST",
                                     headers={"User-Agent": "Mozilla/5.0", "Referer": "https://veiculos.fipe.org.br/",
                                              "Content-Type": "application/x-www-form-urlencoded"})
        for tentativa in range(3):
            try:
                with urllib.request.urlopen(req, timeout=40) as r:
                    j = json.loads(r.read().decode("utf-8"))
                break
            except Exception as e:  # noqa: BLE001
                if tentativa == 2:
                    raise
                time.sleep(10 * (tentativa + 1))
        self.ultimo = time.time()
        json.dump({"metodo": metodo, "dados": dados, "resposta": j}, open(arq, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        return j

    def tabela(self, mes="novembro/2026"):
        for t in self.post("ConsultarTabelaDeReferencia"):
            if t["Mes"].strip().lower() == mes:
                return t["Codigo"]
        raise SystemExit(f"tabela {mes} não encontrada")
