# Criptografia RSA

Implementação didática do algoritmo **RSA** em Python, pelo terminal: gera o par de chaves, criptografa e descriptografa mensagens.

Projeto acadêmico para estudo de segurança da informação.

## Como funciona

1. Gera dois números primos aleatórios `p` e `q` com o tamanho em bits escolhido.
2. Calcula `n = p × q` e o totiente de Euler `φ(n) = (p − 1)(q − 1)`.
3. Escolhe `e` com `mdc(e, φ(n)) = 1` e calcula `d`, o inverso modular de `e`.
4. Chave pública: `(e, n)`. Chave privada: `(d, n)`.
5. Cada caractere da mensagem é criptografado com `c = mᵉ mod n` e descriptografado com `m = cᵈ mod n`.

## Como executar

Requisito: Python 3.8 ou superior (não usa bibliotecas externas).

```bash
python criptografiaRSA.py
```

O menu oferece:

1. **Criptografar:** gera as chaves (sugestão: entre 10 e 56 bits), pede a chave pública e a mensagem.
2. **Decriptografar:** pede a chave privada e a mensagem criptografada no formato `[...]`.
3. **Sair**

Criptografando a mensagem "Olá, UNIP!" com chaves de 16 bits:

![Gerando as chaves e criptografando](docs/img/criptografar.png)

E voltando ao texto original com a chave privada:

![Decriptografando com a chave privada](docs/img/decriptografar.png)

O programa salva `chave_publica.txt`, `chave_privada.txt` e `mensagem_criptografada.txt` na pasta atual. Esses arquivos não vão para o Git.

## Aviso

É um projeto para aprendizado. Ele criptografa caractere por caractere, sem padding, com chaves pequenas e `random` (que não é criptograficamente seguro). Não use para proteger dados reais.
