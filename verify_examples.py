"""Reproduce the harmonic and anharmonic examples with standard-library Python.

Rational arithmetic checks the switch and terminal conditions, exponential
decay factors, and jump works. A floating-point check compares all sequences
on a finite grid, including waits and reversals. The written proof establishes
global optimality among deterministic protocols in the model.
Rational Taylor bounds verify the numerical enclosure in the anharmonic example.
"""
from fractions import Fraction
from itertools import product
from math import exp, isclose, log


STIFFNESSES = (1, 2, 3, 4)


def variance_after(variance, stiffness, duration):
    equilibrium_variance = 1 / stiffness
    return equilibrium_variance + (variance - equilibrium_variance) * exp(
        -2 * stiffness * duration
    )


def work_for_schedule(initial, final, schedule, durations):
    variance = 1 / initial
    previous = initial
    work = 0.0
    for stiffness, duration in zip(schedule, durations):
        work += (stiffness - previous) * variance / 2
        variance = variance_after(variance, stiffness, duration)
        previous = stiffness
    return work + (final - previous) * variance / 2


def reward_speed(stiffness, final, variance, direction):
    return abs(final - stiffness) / Fraction(2), 2 * direction * (stiffness * variance - 1)


def verify_example(
    label, stiffness_sequence, decay_factors, *, threshold, switch, terminal, expected_work
):
    initial, first_stiffness, second_stiffness, final = stiffness_sequence
    direction = 1 if final > initial else -1
    starting_variance = Fraction(1, initial)
    variances = (starting_variance, switch, terminal)
    assert direction * (starting_variance - switch) > 0
    assert direction * (switch - terminal) > 0
    assert sum(
        (after - before) * variance / 2
        for before, after, variance in zip(stiffness_sequence, stiffness_sequence[1:], variances)
    ) == expected_work

    hold_times = []
    for stiffness, start, end, decay in zip(
        (first_stiffness, second_stiffness), variances, variances[1:], decay_factors
    ):
        equilibrium_variance = Fraction(1, stiffness)
        assert 0 < decay < 1
        assert end == equilibrium_variance + (start - equilibrium_variance) * decay
        hold_times.append(-log(float(decay)) / (2 * stiffness))

    first_reward, first_speed = reward_speed(first_stiffness, final, switch, direction)
    second_reward, second_speed = reward_speed(second_stiffness, final, switch, direction)
    assert first_speed > 0 and second_speed > 0
    first_score = first_reward - threshold / first_speed
    second_score = second_reward - threshold / second_speed
    assert first_score == second_score > 0
    terminal_rates = [
        reward * speed
        for reward, speed in (
            reward_speed(k, final, terminal, direction) for k in STIFFNESSES
        )
    ]
    assert max(terminal_rates) == threshold
    assert terminal_rates[STIFFNESSES.index(second_stiffness)] == threshold
    assert isclose(
        variance_after(float(starting_variance), first_stiffness, hold_times[0]),
        float(switch),
        rel_tol=0,
        abs_tol=1e-14,
    )
    assert isclose(
        variance_after(float(switch), second_stiffness, hold_times[1]),
        float(terminal),
        rel_tol=0,
        abs_tol=1e-14,
    )

    duration_grid = (hold_times[0] / 4,) * 4 + (hold_times[1] / 4,) * 4
    reference = (first_stiffness,) * 4 + (second_stiffness,) * 4
    expected_grid_work = work_for_schedule(initial, final, reference, duration_grid)
    assert isclose(expected_grid_work, float(expected_work), rel_tol=0, abs_tol=1e-14)
    grid_optimum = min(
        work_for_schedule(initial, final, candidate, duration_grid)
        for candidate in product(STIFFNESSES, repeat=len(duration_grid))
    )
    assert isclose(grid_optimum, float(expected_work), rel_tol=0, abs_tol=1e-14)
    direct_jump = Fraction(final - initial, 2 * initial)
    slow_limit = sum(
        Fraction(next_stiffness - stiffness, 2 * stiffness)
        for stiffness, next_stiffness in zip(
            stiffness_sequence, stiffness_sequence[1:]
        )
    )
    assert slow_limit < expected_work < direct_jump
    print(
        f"{label}: horizon {sum(hold_times):.12f}, work {expected_work}, "
        f"direct jump {direct_jump}, slow limit {slow_limit}, "
        f"minimum of 65536 schedules {grid_optimum:.12f}"
    )


def exp_negative_bounds(argument):
    """Bound exp(-argument) for 0 <= argument <= 2 by alternating sums."""
    assert 0 <= argument <= 2
    term = total = Fraction(1)
    for order in range(1, 29):
        term *= -argument / order
        total += term
    return total - term * argument / 29, total


def verify_anharmonic_example():
    horizon = Fraction(1, 100)
    gaussian_lower, gaussian_upper = exp_negative_bounds(Fraction(1, 2))
    decay_lower, decay_upper = exp_negative_bounds(Fraction(2))
    minimum_saving = (1 - decay_upper) * horizon / 8
    maximum_saving = (1 - decay_lower) * horizon / 8

    lower = 1 - gaussian_upper - maximum_saving - 11 * horizon**2
    upper = 1 - gaussian_lower - minimum_saving + 4 * horizon**2
    displayed_lower, displayed_upper = "0.3912885093", "0.3927885094"
    assert Fraction(displayed_lower) <= lower <= upper <= Fraction(displayed_upper)
    assert minimum_saving - 4 * horizon**2 > Fraction(47, 70_000)
    print(f"Anharmonic example: infimum of mean work in [{displayed_lower}, {displayed_upper}]")
    print("Two-jump protocol improves on the direct jump by more than 47/70000.")


if __name__ == "__main__":
    verify_example(
        "Compression",
        (1, 2, 3, 4),
        (Fraction(1, 3), Fraction(1, 2)),
        threshold=Fraction(1, 2),
        switch=Fraction(2, 3),
        terminal=Fraction(1, 2),
        expected_work=Fraction(13, 12),
    )
    verify_example(
        "Decompression",
        (4, 3, 2, 1),
        (Fraction(2, 5), Fraction(1, 3)),
        threshold=Fraction(2, 15),
        switch=Fraction(3, 10),
        terminal=Fraction(13, 30),
        expected_work=Fraction(-59, 120),
    )
    verify_anharmonic_example()
