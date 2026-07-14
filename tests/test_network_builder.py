import pandapipes as pp
import pytest

from src.network_builder import build_basic_network


def test_network_has_expected_components():
    """Check whether the network contains all expected components."""

    net = build_basic_network()

    assert len(net.junction) == 5
    assert len(net.pipe) == 4
    assert len(net.sink) == 3
    assert len(net.ext_grid) == 1


def test_total_consumer_mass_flow():
    """Check whether total consumer demand equals 1.8 kg/s."""

    net = build_basic_network()

    total_mass_flow = net.sink["mdot_kg_per_s"].sum()

    assert total_mass_flow == pytest.approx(1.8)


def test_hydraulic_simulation_converges():
    """Check whether the hydraulic simulation converges successfully."""

    net = build_basic_network()

    pp.pipeflow(net, mode="hydraulics")

    assert bool(net.converged)
    assert not net.res_junction["p_bar"].isna().any()
    assert not net.res_pipe["v_mean_m_per_s"].isna().any()