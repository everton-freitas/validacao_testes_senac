import pytest
# Importação da lógica separada do sistema (atendendo ao RNF02)
from sistema_reservas import SistemaReservas

@pytest.fixture
def sistema():
    """Fixture para inicializar o sistema limpo antes de cada teste."""
    return SistemaReservas()

def test_cadastrar_aluno(sistema):
    """Testa se o sistema permite o cadastro de um novo aluno (RF01)."""
    resultado = sistema.cadastrar_aluno("Everton", "123")
    assert resultado == True
    assert "123" in sistema.alunos

def test_consultar_salas_disponiveis(sistema):
    """Testa se o sistema retorna as salas disponíveis (RF02)."""
    salas = sistema.consultar_salas()
    assert isinstance(salas, list) # Espera-se que retorne uma lista

def test_realizar_reserva(sistema):
    """Testa a reserva de uma sala por um aluno cadastrado (RF03)."""
    sistema.cadastrar_aluno("Everton", "123")
    sucesso = sistema.reservar_sala("123", "Sala A", "14:00")
    assert sucesso == True

def test_impedir_reserva_duplicada(sistema):
    """Testa se o sistema bloqueia reservas para horários já ocupados (RF04)."""
    sistema.cadastrar_aluno("Everton", "123")
    sistema.cadastrar_aluno("Joao", "456")
    
    # Primeira reserva ocorre com sucesso
    sistema.reservar_sala("123", "Sala A", "14:00")

    # A segunda tentativa no mesmo horário deve falhar
    sucesso = sistema.reservar_sala("456", "Sala A", "14:00")
    assert sucesso == False

def test_consultar_historico(sistema):
    """Testa se o sistema permite consultar o histórico de reservas do aluno (RF05)."""
    sistema.cadastrar_aluno("Everton", "123")
    sistema.reservar_sala("123", "Sala A", "14:00")

    historico = sistema.consultar_historico("123")
    assert len(historico) > 0
    assert "Sala A" in historico[0]