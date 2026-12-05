from src.quantum_cbom import QuantumCBOMEngine


def test_moscas_theorem_detects_quantum_exposure():
    engine = QuantumCBOMEngine()
    # X=7 years shelf life + Y=2 years migration = 9 > Z=7
    result = engine.evaluate_moscas_theorem(
        data_shelf_life_x=7, migration_time_y=2, pqc_ready=False
    )
    assert "CRITICAL" in result["status"]
    assert result["exposure_years"] == 9


def test_moscas_theorem_passes_when_pqc_ready():
    engine = QuantumCBOMEngine()
    result = engine.evaluate_moscas_theorem(
        data_shelf_life_x=10, migration_time_y=3, pqc_ready=True
    )
    assert result["status"] == "QUANTUM PROTECTED"
    assert result["urgency"] == "Low"
