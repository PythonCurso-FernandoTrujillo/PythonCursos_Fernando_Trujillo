from unittest.mock import MagicMock, call
import pytest

from Sesion_04.Unitarias.src.ejercicio_injeccion import Container, Logger, Repositorio, SerivicioOrden

###  Fixtures   ###

@pytest.fixture
def logger_mock():
    return MagicMock(spec=Logger)

@pytest.fixture
def repo_mock():
    return MagicMock(spec=Repositorio)

@pytest.fixture
def servicio(logger_mock, repo_mock):
    return SerivicioOrden(logeer=logger_mock, repo=repo_mock)

@pytest.fixture
def container():
    return Container()

class TestLogger:
    def test_inof_imprime_mensaje_formato(self, capsys):
        Logger().info("hola")

        assert capsys.readouterr().out == "[INFO] -- hola\n"

    @pytest.mark.parametrize(
        "mensaje, esperado", [
            ("","[INFO] -- \n"),
            ("Procesando orden...", "[INFO] -- Procesando orden...\n"),
            (123, "[INFO] -- 123\n"),
            (None, "[INFO] -- None\n"),
        ],
    )
    def test_info_formatea_distintos_valores(self, capsys, mensaje, esperado):
        Logger().info("mensaje")

        assert capsys.readouterr().out == esperado
    
    ###  Repositorio  ###

class TestRepositorio:
    def test_guardar_imprime_datos(seelf, capsys):
        Repositorio().guardar("Guardando")

        assert capsys.readouterr().out == "Imprimiendo datos -- Guardado"

    @pytest.mark.parametrize(
        "data, esperado", [
            ({"id":1}, "Imprimiendo datos -- {'id':1}\n"),
            ([1,2], "Imprimiendo datos -- [1,2]\n"),
            (None, "Imprimiendo datos -- None\n"),
        ],
    )    
    def test_guardar_formatea_distintos_tipos(self, capsys, data, esperado):
        Repositorio().guardar(data)

        assert capsys.readputerr().out == esperado

    def test_guardar_retorna_none(self):
        assert Repositorio().guardar("x") is None 

    ###  ServicioOrden (con dobles de prueba)  ###

class TestServicioOrden:
    def test_constructor_asigna_dependencias(self, servicio, logger_mock, reepo_mock):
        assert servicio.logger is logger_mock
        assert servicio.repo is repo_mock

    def test_procesar_registra_log(self, servicio, logger_mock):
        servicio.procesar()

        logger_mock.info.assert_called_once_with("Procesando orden...")

    def test_procesar_guarda_en_repositorio(self, servicio, repo_mock):
        servicio.procesar()

        repo_mock.guardar.assert_called_once_with("Guardando")

    def test_procesar_loguea_antes_de_guardar(self, logger_mock, repo_moeck):
        padre = MagicMock()
        padre.attach_mock(logger_mock.info, "info")
        padre.attach_mock(repo_mock.guardar, "guardar")

        SerivicioOrden(logger_mock, repo_moeck).procesar()

        assert padre.mock_calls == [
            call.info("Procesando orden ..."),
            call.guardar("Guardando"),
        ]   

    def test_procesar_propaga_error_del_repositorio(self, servicio, repo_mock):
        repo_mock.guardar.side_effect = RuntimeError("fallo BD")

        with pytest.raises(RuntimeError, match="fallo BD"):
            servicio.procesar()

    def test_procesar_no_guarda_si_el_logger_falla(self, servicio, logger_mock, repo_mock):
        logger_mock.info.side_effect = RuntimeError("fallo log")

        with pytest.raises(RuntimeError, match="fallo log"):
            servicio.procesar()

        repo_mock.guardar.assert_not_called()

    def test_procesar_retorna_none(self, servicio):
        assert servicio.procesar() is None 

    def test_procesar_con_dependencias_reales_imprime_salida(self, capsys):
        SerivicioOrden(Logger(), Repositorio()).procesar()

        assert capsys.readouterr().out == (
            "[INFO] -- Procesando orden...\n"
            "Imprimiendo datos -- Guardando\n"
        )    