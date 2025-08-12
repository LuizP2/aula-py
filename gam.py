# 🎮 Exercício 3: RPG Simples - Sistema de Personagens
# Demonstração de Herança e Interação entre Classes

import random


class Personagem:
    """Classe base para todos os personagens do jogo"""

    def __init__(self, nome):
        self.nome = nome
        self.vida_maxima = 100
        self.vida_atual = 100
        self.forca = 20
        self.nivel = 1
        self.vivo = True
        print(f"⚔️ {self.nome} entrou no jogo!")

    def atacar(self, inimigo):
        """Ataque básico - cada classe filha pode sobrescrever"""
        if not self.vivo:
            return f"{self.nome} não pode atacar (morreu)! 💀"

        # Dano base com um pouco de aleatoriedade
        dano_base = self.forca + random.randint(1, 10)
        dano_final = max(1, dano_base)  # Garante pelo menos 1 de dano

        resultado_ataque = f"⚔️ {self.nome} ataca {inimigo.nome} causando {dano_final} de dano!"
        resultado_defesa = inimigo.receber_dano(dano_final)

        return resultado_ataque + "\n" + resultado_defesa

    def receber_dano(self, dano):
        """Recebe dano e verifica se morreu"""
        self.vida_atual -= dano

        if self.vida_atual <= 0:
            self.vida_atual = 0
            self.vivo = False
            return f"💀 {self.nome} foi derrotado!"

        return f"❤️ {self.nome} - Vida: {self.vida_atual}/{self.vida_maxima}"

    def curar(self, pontos=20):
        """Cura o personagem"""
        if not self.vivo:
            return f"{self.nome} não pode ser curado (morreu)!"

        vida_anterior = self.vida_atual
        self.vida_atual = min(self.vida_maxima, self.vida_atual + pontos)
        cura_real = self.vida_atual - vida_anterior

        return f"💚 {self.nome} se curou em {cura_real} pontos! Vida: {self.vida_atual}/{self.vida_maxima}"

    def status(self):
        """Mostra informações do personagem"""
        status_vida = "💀 MORTO" if not self.vivo else f"❤️ {self.vida_atual}/{self.vida_maxima}"
        return f"""
🎭 === {self.nome} ===
   Classe: {self.__class__.__name__}
   Nível: {self.nivel}
   Vida: {status_vida}
   Força: {self.forca}
   Status: {'Vivo' if self.vivo else 'Morto'}
"""


class Guerreiro(Personagem):
    """Guerreiro: Mais vida e força, ataques físicos poderosos"""

    def __init__(self, nome):
        super().__init__(nome)
        self.vida_maxima = 150  # Mais resistente
        self.vida_atual = 150
        self.forca = 30  # Mais forte
        self.armadura = 10
        print(f"🛡️ {self.nome} é um Guerreiro forte e resistente!")

    def atacar(self, inimigo):
        """Ataque especial do Guerreiro"""
        if not self.vivo:
            return f"{self.nome} não pode atacar (morreu)! 💀"

        # 25% chance de golpe crítico
        critico = random.randint(1, 100) <= 25

        if critico:
            dano = self.forca * 2 + random.randint(5, 15)
            resultado_ataque = f"💥 GOLPE CRÍTICO! {self.nome} desfere um ataque devastador em {inimigo.nome} causando {dano} de dano!"
        else:
            dano = self.forca + random.randint(5, 15)
            resultado_ataque = f"⚔️ {self.nome} ataca com sua espada causando {dano} de dano em {inimigo.nome}!"

        resultado_defesa = inimigo.receber_dano(dano)
        return resultado_ataque + "\n" + resultado_defesa

    def receber_dano(self, dano):
        """Guerreiro tem armadura que reduz dano"""
        dano_reduzido = max(1, dano - self.armadura)
        self.vida_atual -= dano_reduzido

        if self.vida_atual <= 0:
            self.vida_atual = 0
            self.vivo = False
            return f"💀 O guerreiro {self.nome} caiu em batalha!"

        return f"🛡️ {self.nome} bloqueou {self.armadura} de dano! Vida: {self.vida_atual}/{self.vida_maxima}"


class Mago(Personagem):
    """Mago: Menos vida física, mas tem mana e magias poderosas"""

    def __init__(self, nome):
        super().__init__(nome)
        self.vida_maxima = 80  # Mais frágil
        self.vida_atual = 80
        self.forca = 15  # Menos força física
        self.mana_maxima = 100
        self.mana_atual = 100
        print(f"🔮 {self.nome} é um Mago poderoso com domínio da magia!")

    def atacar(self, inimigo):
        """Ataque mágico do Mago"""
        if not self.vivo:
            return f"{self.nome} não pode atacar (morreu)! 💀"

        if self.mana_atual < 20:
            # Sem mana suficiente, ataque físico fraco
            dano = self.forca + random.randint(1, 5)
            self.mana_atual = min(self.mana_maxima, self.mana_atual + 10)  # Recupera um pouco de mana
            resultado_ataque = f"⚡ {self.nome} está sem mana! Ataque físico fraco em {inimigo.nome} causando {dano} de dano!"
        else:
            # Ataque mágico
            self.mana_atual -= 20
            dano = random.randint(25, 45)  # Dano mágico mais consistente
            magias = ["Bola de Fogo", "Raio Gélido", "Míssil Mágico", "Tempestade Elétrica"]
            magia = random.choice(magias)
            resultado_ataque = f"🔥 {self.nome} lança {magia} em {inimigo.nome} causando {dano} de dano mágico! (Mana: {self.mana_atual}/{self.mana_maxima})"

        resultado_defesa = inimigo.receber_dano(dano)
        return resultado_ataque + "\n" + resultado_defesa

    def curar_magica(self):
        """Cura mágica especial do mago"""
        if not self.vivo or self.mana_atual < 30:
            return f"{self.nome} não tem mana suficiente para curar! (Necessário: 30)"

        self.mana_atual -= 30
        cura = random.randint(30, 50)
        vida_anterior = self.vida_atual
        self.vida_atual = min(self.vida_maxima, self.vida_atual + cura)
        cura_real = self.vida_atual - vida_anterior

        return f"✨ {self.nome} se cura com magia! +{cura_real} vida (Mana: {self.mana_atual}/{self.mana_maxima})"

    def status(self):
        """Status personalizado incluindo mana"""
        base_status = super().status()
        return base_status + f"   Mana: {self.mana_atual}/{self.mana_maxima}\n"


class Arqueiro(Personagem):
    """Arqueiro: Balanceado, com ataques à distância e alta agilidade"""

    def __init__(self, nome):
        super().__init__(nome)
        self.vida_maxima = 120
        self.vida_atual = 120
        self.forca = 25
        self.agilidade = 30
        self.flechas = 20
        print(f"🏹 {self.nome} é um Arqueiro ágil e preciso!")

    def atacar(self, inimigo):
        """Ataque à distância do Arqueiro"""
        if not self.vivo:
            return f"{self.nome} não pode atacar (morreu)! 💀"

        if self.flechas <= 0:
            # Sem flechas, ataque corpo a corpo
            dano = self.forca + random.randint(1, 8)
            resultado_ataque = f"⚔️ {self.nome} está sem flechas! Ataque corpo a corpo em {inimigo.nome} causando {dano} de dano!"
        else:
            self.flechas -= 1
            # 20% chance de tiro certeiro
            tiro_certeiro = random.randint(1, 100) <= 20

            if tiro_certeiro:
                dano = self.forca * 2 + random.randint(10, 20)
                resultado_ataque = f"🎯 TIRO CERTEIRO! {self.nome} acerta bem no alvo! {dano} de dano em {inimigo.nome}! (Flechas: {self.flechas})"
            else:
                dano = self.forca + random.randint(8, 18)
                resultado_ataque = f"🏹 {self.nome} dispara uma flecha em {inimigo.nome} causando {dano} de dano! (Flechas: {self.flechas})"

        resultado_defesa = inimigo.receber_dano(dano)
        return resultado_ataque + "\n" + resultado_defesa

    def esquivar(self):
        """Habilidade especial: chance de esquivar do próximo ataque"""
        if not self.vivo:
            return f"{self.nome} não pode esquivar (morreu)!"

        chance_esquiva = random.randint(1, 100)
        if chance_esquiva <= self.agilidade:
            return f"💨 {self.nome} se preparou para esquivar do próximo ataque!"
        else:
            return f"❌ {self.nome} tentou se posicionar para esquivar, mas não conseguiu!"

    def status(self):
        """Status personalizado incluindo flechas"""
        base_status = super().status()
        return base_status + f"   Flechas: {self.flechas}\n   Agilidade: {self.agilidade}\n"


def batalhar(personagem1, personagem2):
    """Sistema de batalha entre dois personagens"""
    print(f"\n🥊 === BATALHA ÉPICA ===")
    print(f"⚔️ {personagem1.nome} VS {personagem2.nome} ⚔️\n")

    rodada = 1

    while personagem1.vivo and personagem2.vivo:
        print(f"🔥 --- RODADA {rodada} ---")

        # Personagem 1 ataca
        if personagem1.vivo:
            print(personagem1.atacar(personagem2))
            print()

        # Personagem 2 ataca (se ainda estiver vivo)
        if personagem2.vivo:
            print(personagem2.atacar(personagem1))
            print()

        # Mostra status dos dois
        print("📊 STATUS ATUAL:")
        print(f"   {personagem1.nome}: {personagem1.vida_atual}/{personagem1.vida_maxima} HP")
        print(f"   {personagem2.nome}: {personagem2.vida_atual}/{personagem2.vida_maxima} HP")
        print("-" * 50)

        rodada += 1

        # Evita batalhas infinitas
        if rodada > 20:
            print("⏰ Batalha muito longa! Empate!")
            break

    # Determina o vencedor
    if personagem1.vivo and not personagem2.vivo:
        print(f"🏆 {personagem1.nome} VENCEU a batalha!")
    elif personagem2.vivo and not personagem1.vivo:
        print(f"🏆 {personagem2.nome} VENCEU a batalha!")
    else:
        print("🤝 EMPATE! Ambos os guerreiros lutaram bravamente!")


# === TESTE DO SISTEMA ===
if __name__ == "__main__":
    print("🎮 === SISTEMA RPG SIMPLES ===\n")

    # Criando personagens de diferentes classes
    guerreiro = Guerreiro("Aragorn")
    mago = Mago("Gandalf")
    arqueiro = Arqueiro("Legolas")

    print("\n📋 STATUS INICIAL:")
    print(guerreiro.status())
    print(mago.status())
    print(arqueiro.status())

    # Testando habilidades especiais
    print("🎯 === TESTANDO HABILIDADES ESPECIAIS ===")
    print(mago.curar_magica())
    print(arqueiro.esquivar())
    print()

    # Batalha épica!
    batalhar(guerreiro, mago)

    print("\n" + "=" * 60)
    print("🎉 Fim da demonstração do sistema RPG!")
    print("💡 Experimente criar seus próprios personagens e batalhas!")