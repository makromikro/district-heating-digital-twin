from __future__ import annotations

import pandapipes as pp


def build_basic_network():
    """Create a small demonstration district-heating network."""

    net = pp.create_empty_network(
        fluid="water",
        name="Basic District Heating Digital Twin",
    )

    supply = pp.create_junction(
        net,
        pn_bar=5.0,
        tfluid_k=353.15,
        name="Supply",
    )

    distribution = pp.create_junction(
        net,
        pn_bar=5.0,
        tfluid_k=348.15,
        name="Distribution Node",
    )

    consumer_1 = pp.create_junction(
        net,
        pn_bar=5.0,
        tfluid_k=343.15,
        name="Consumer 1",
    )

    consumer_2 = pp.create_junction(
        net,
        pn_bar=5.0,
        tfluid_k=343.15,
        name="Consumer 2",
    )

    consumer_3 = pp.create_junction(
        net,
        pn_bar=5.0,
        tfluid_k=343.15,
        name="Consumer 3",
    )

    pp.create_ext_grid(
        net,
        junction=supply,
        p_bar=5.0,
        t_k=353.15,
        type="pt",
        name="Heating Plant",
    )

    pp.create_pipe_from_parameters(
        net,
        from_junction=supply,
        to_junction=distribution,
        length_km=0.5,
        diameter_m=0.15,
        k_mm=0.1,
        name="Main Supply Pipe",
    )

    consumers = [
        (consumer_1, 0.8, "Consumer 1"),
        (consumer_2, 0.6, "Consumer 2"),
        (consumer_3, 0.4, "Consumer 3"),
    ]

    for junction, mass_flow, name in consumers:
        pp.create_pipe_from_parameters(
            net,
            from_junction=distribution,
            to_junction=junction,
            length_km=0.25,
            diameter_m=0.08,
            k_mm=0.1,
            name=f"Pipe to {name}",
        )

        pp.create_sink(
            net,
            junction=junction,
            mdot_kg_per_s=mass_flow,
            name=f"{name} Demand",
        )

    return net