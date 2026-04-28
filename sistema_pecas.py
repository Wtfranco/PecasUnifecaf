"""
Sistema de Gestão de Peças Industriais
Desafio de Automação Digital - Faculdade
"""

# ============================================================
# ESTRUTURA DE DADOS GLOBAL
# ============================================================

pecas = []          # Lista de todas as peças cadastradas
caixas = []         # Lista de caixas fechadas
caixa_atual = []    # Caixa em aberto no momento
CAPACIDADE_CAIXA = 10

# ============================================================
# CRITÉRIOS DE QUALIDADE
# ============================================================

PESO_MIN = 95
PESO_MAX = 105
CORES_VALIDAS = ["azul", "verde"]
COMPRIMENTO_MIN = 10
COMPRIMENTO_MAX = 20

# ============================================================
# FUNÇÕES DE VALIDAÇÃO
# ============================================================

def avaliar_peca(peso, cor, comprimento):
    """
    Avalia se uma peça está aprovada ou reprovada.
    Retorna uma tupla (aprovada: bool, motivos: list[str])
    """
    motivos = []

    if not (PESO_MIN <= peso <= PESO_MAX):
        motivos.append(
            f"Peso fora do intervalo ({peso}g — esperado entre {PESO_MIN}g e {PESO_MAX}g)"
        )

    if cor.lower() not in CORES_VALIDAS:
        motivos.append(
            f"Cor inválida ('{cor}' — aceitas: {', '.join(CORES_VALIDAS)})"
        )

    if not (COMPRIMENTO_MIN <= comprimento <= COMPRIMENTO_MAX):
        motivos.append(
            f"Comprimento fora do intervalo ({comprimento}cm — esperado entre {COMPRIMENTO_MIN}cm e {COMPRIMENTO_MAX}cm)"
        )

    aprovada = len(motivos) == 0
    return aprovada, motivos


def armazenar_peca_aprovada(peca):
    """
    Armazena a peça na caixa atual.
    Quando a caixa atinge 10 peças, fecha e abre uma nova.
    """
    global caixa_atual, caixas

    caixa_atual.append(peca["id"])

    if len(caixa_atual) == CAPACIDADE_CAIXA:
        numero_caixa = len(caixas) + 1
        caixas.append({
            "numero": numero_caixa,
            "pecas": caixa_atual.copy()
        })
        print(f"\n  📦 Caixa #{numero_caixa} fechada com {CAPACIDADE_CAIXA} peças!")
        caixa_atual = []

# ============================================================
# FUNÇÕES DO MENU
# ============================================================

def cadastrar_peca():
    """Opção 1 — Cadastra uma nova peça com validação."""
    print("\n" + "=" * 50)
    print("  CADASTRAR NOVA PEÇA")
    print("=" * 50)

    # Geração automática de ID
    novo_id = len(pecas) + 1
    print(f"  ID gerado automaticamente: {novo_id}")

    # Coleta e validação de entradas
    while True:
        try:
            peso = float(input("  Peso (g): ").strip())
            break
        except ValueError:
            print("  ⚠  Digite um número válido para o peso.")

    cor = input("  Cor: ").strip()

    while True:
        try:
            comprimento = float(input("  Comprimento (cm): ").strip())
            break
        except ValueError:
            print("  ⚠  Digite um número válido para o comprimento.")

    # Avaliação de qualidade
    aprovada, motivos = avaliar_peca(peso, cor, comprimento)

    peca = {
        "id": novo_id,
        "peso": peso,
        "cor": cor.lower(),
        "comprimento": comprimento,
        "aprovada": aprovada,
        "motivos": motivos
    }

    pecas.append(peca)

    if aprovada:
        armazenar_peca_aprovada(peca)
        print(f"\n  ✅ Peça #{novo_id} APROVADA e armazenada com sucesso!")
    else:
        print(f"\n  ❌ Peça #{novo_id} REPROVADA pelos seguintes motivos:")
        for motivo in motivos:
            print(f"     • {motivo}")


def listar_pecas():
    """Opção 2 — Lista peças aprovadas e reprovadas."""
    print("\n" + "=" * 50)
    print("  LISTA DE PEÇAS")
    print("=" * 50)

    if not pecas:
        print("  Nenhuma peça cadastrada ainda.")
        return

    aprovadas = [p for p in pecas if p["aprovada"]]
    reprovadas = [p for p in pecas if not p["aprovada"]]

    print(f"\n  ✅ APROVADAS ({len(aprovadas)}):")
    if aprovadas:
        print(f"  {'ID':<6} {'Peso(g)':<10} {'Cor':<10} {'Comp.(cm)':<12}")
        print("  " + "-" * 40)
        for p in aprovadas:
            print(f"  {p['id']:<6} {p['peso']:<10} {p['cor']:<10} {p['comprimento']:<12}")
    else:
        print("  Nenhuma peça aprovada.")

    print(f"\n  ❌ REPROVADAS ({len(reprovadas)}):")
    if reprovadas:
        print(f"  {'ID':<6} {'Peso(g)':<10} {'Cor':<10} {'Comp.(cm)':<12} Motivo(s)")
        print("  " + "-" * 70)
        for p in reprovadas:
            motivos_str = " | ".join(p["motivos"])
            print(f"  {p['id']:<6} {p['peso']:<10} {p['cor']:<10} {p['comprimento']:<12} {motivos_str}")
    else:
        print("  Nenhuma peça reprovada.")


def remover_peca():
    """Opção 3 — Remove uma peça cadastrada pelo ID."""
    print("\n" + "=" * 50)
    print("  REMOVER PEÇA")
    print("=" * 50)

    if not pecas:
        print("  Nenhuma peça cadastrada para remover.")
        return

    try:
        id_remover = int(input("  Digite o ID da peça a remover: ").strip())
    except ValueError:
        print("  ⚠  ID inválido.")
        return

    peca_encontrada = None
    for p in pecas:
        if p["id"] == id_remover:
            peca_encontrada = p
            break

    if not peca_encontrada:
        print(f"  ⚠  Peça #{id_remover} não encontrada.")
        return

    confirmacao = input(
        f"  Confirmar remoção da peça #{id_remover} "
        f"(Peso: {peca_encontrada['peso']}g, Cor: {peca_encontrada['cor']})? (s/n): "
    ).strip().lower()

    if confirmacao == "s":
        pecas.remove(peca_encontrada)

        # Se era aprovada, remove da caixa atual (se ainda estiver lá)
        if peca_encontrada["aprovada"] and id_remover in caixa_atual:
            caixa_atual.remove(id_remover)

        print(f"  🗑  Peça #{id_remover} removida com sucesso.")
    else:
        print("  Remoção cancelada.")


def listar_caixas():
    """Opção 4 — Lista as caixas fechadas."""
    print("\n" + "=" * 50)
    print("  CAIXAS FECHADAS")
    print("=" * 50)

    if not caixas:
        print("  Nenhuma caixa fechada ainda.")
    else:
        for caixa in caixas:
            ids = ", ".join(str(i) for i in caixa["pecas"])
            print(f"\n  📦 Caixa #{caixa['numero']} — {len(caixa['pecas'])} peças")
            print(f"     IDs: {ids}")

    if caixa_atual:
        ids = ", ".join(str(i) for i in caixa_atual)
        print(f"\n  📂 Caixa em aberto — {len(caixa_atual)}/{CAPACIDADE_CAIXA} peças")
        print(f"     IDs: {ids}")
    else:
        print("\n  📂 Caixa em aberto — vazia (0 peças)")


def gerar_relatorio():
    """Opção 5 — Gera o relatório consolidado final."""
    print("\n" + "=" * 60)
    print("         RELATÓRIO FINAL — SISTEMA DE GESTÃO DE PEÇAS")
    print("=" * 60)

    total = len(pecas)
    aprovadas = [p for p in pecas if p["aprovada"]]
    reprovadas = [p for p in pecas if not p["aprovada"]]

    print(f"\n  Total de peças cadastradas : {total}")
    print(f"  Total de peças APROVADAS   : {len(aprovadas)}")
    print(f"  Total de peças REPROVADAS  : {len(reprovadas)}")

    # Caixas
    total_caixas = len(caixas)
    if caixa_atual:
        total_caixas += 1
    print(f"  Caixas utilizadas          : {total_caixas} "
          f"({len(caixas)} fechada(s) + {'1 em aberto' if caixa_atual else '0 em aberto'})")

    # Detalhamento das reprovações
    if reprovadas:
        print("\n  --- DETALHAMENTO DAS REPROVAÇÕES ---")

        # Contagem por tipo de motivo
        peso_fail = sum(
            1 for p in reprovadas
            if any("Peso" in m for m in p["motivos"])
        )
        cor_fail = sum(
            1 for p in reprovadas
            if any("Cor" in m for m in p["motivos"])
        )
        comp_fail = sum(
            1 for p in reprovadas
            if any("Comprimento" in m for m in p["motivos"])
        )

        if peso_fail:
            print(f"  • Peso fora do padrão      : {peso_fail} peça(s)")
        if cor_fail:
            print(f"  • Cor inválida             : {cor_fail} peça(s)")
        if comp_fail:
            print(f"  • Comprimento fora do padrão: {comp_fail} peça(s)")

        print("\n  Peças reprovadas (IDs): ", end="")
        print(", ".join(str(p["id"]) for p in reprovadas))

    # Taxa de aprovação
    if total > 0:
        taxa = (len(aprovadas) / total) * 100
        print(f"\n  Taxa de aprovação          : {taxa:.1f}%")

    print("\n" + "=" * 60)


# ============================================================
# MENU PRINCIPAL
# ============================================================

def exibir_menu():
    print("\n" + "=" * 50)
    print("   🏭  SISTEMA DE CONTROLE DE PEÇAS INDUSTRIAIS")
    print("=" * 50)
    print("  1. Cadastrar nova peça")
    print("  2. Listar peças aprovadas / reprovadas")
    print("  3. Remover peça cadastrada")
    print("  4. Listar caixas fechadas")
    print("  5. Gerar relatório final")
    print("  0. Sair")
    print("=" * 50)


def main():
    print("\n  Bem-vindo ao Sistema de Gestão de Peças Industriais!")

    while True:
        exibir_menu()
        opcao = input("  Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_peca()
        elif opcao == "2":
            listar_pecas()
        elif opcao == "3":
            remover_peca()
        elif opcao == "4":
            listar_caixas()
        elif opcao == "5":
            gerar_relatorio()
        elif opcao == "0":
            print("\n  👋 Encerrando o sistema. Até mais!\n")
            break
        else:
            print("  ⚠  Opção inválida. Tente novamente.")

        input("\n  Pressione ENTER para continuar...")


if __name__ == "__main__":
    main()
