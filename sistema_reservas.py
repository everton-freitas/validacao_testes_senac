class SistemaReservas:
    def __init__(self):
        # Estruturas de dados em memória para simular o banco de dados
        self.alunos = {}  # Dicionário: {matricula: nome}
        self.salas = ["Sala A", "Sala B", "Sala C"]  # Salas disponíveis
        self.reservas = []  # Lista de dicionários com as reservas ativas
        self.historico = {} # Dicionário: {matricula: ["Sala X às HH:MM"]}

    def cadastrar_aluno(self, nome, matricula):
        """RF01: O sistema deve permitir o cadastro de um novo aluno."""
        if matricula not in self.alunos:
            self.alunos[matricula] = nome
            self.historico[matricula] = []
            return True
        return False

    def consultar_salas(self):
        """RF02: O sistema deve permitir consultar as salas disponíveis."""
        return self.salas

    def reservar_sala(self, matricula, sala, horario):
        """RF03 e RF04: O aluno deve poder realizar uma reserva, impedindo horários ocupados."""
        # Verifica se o aluno e a sala existem
        if matricula not in self.alunos or sala not in self.salas:
            return False

        # RF04: Impede reservas para horários já ocupados na mesma sala
        for reserva in self.reservas:
            if reserva['sala'] == sala and reserva['horario'] == horario:
                return False 

        # RF03: Realiza a reserva
        nova_reserva = {'matricula': matricula, 'sala': sala, 'horario': horario}
        self.reservas.append(nova_reserva)
        
        # Adiciona ao histórico do aluno
        self.historico[matricula].append(f"{sala} às {horario}")
        return True

    def consultar_historico(self, matricula):
        """RF05: O sistema deve permitir consultar o histórico de reservas realizadas."""
        if matricula in self.historico:
            return self.historico[matricula]
        return []