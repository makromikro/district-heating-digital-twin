from __future__ import annotations

import pandapipes as pp

from src.network_builder import build_basic_network


def run_simulation():
    """Build and calculate the hydraulic network."""

    net = build_basic_network()

    pp.pipeflow(
        net,
        mode="hydraulics",
        iter=100,
    )

    return net


def print_results(net) -> None:
    print("\nSimulation converged:")
    print(net.converged)

    print("\nJunction results:")
    print(net.res_junction.round(3))

    print("\nPipe results:")
    columns = [
        "mdot_from_kg_per_s",
        "v_mean_m_per_s",
        "p_from_bar",
        "p_to_bar",
    ]

    print(net.res_pipe[columns].round(3))


if __name__ == "__main__":
    network = run_simulation()
    print_results(network)