"""Tests of the hypotheses in HYPOTHESES.md, one subcommand each:

    hypotheses.py masses        H1: the nuclei-at-rest error against m/M (seconds)
    hypotheses.py population    H2: the walkers' bias against spread and number of walkers (M3)
    hypotheses.py correlation   H3: how long the energy stays correlated, against nuclear mass (M3)
    hypotheses.py darwin        H4: the contact term of Klein-Gordon and Dirac hydrogen, and with g != 2
    hypotheses.py ring          H5: deterministic collisions of a heavy ball among light ones on a ring
    hypotheses.py scaling       H6: the m/M coefficient as c_inf - b sqrt(m/M), from the muonic ions alone
    hypotheses.py lamb          H7: the anomalous moment's part of the Lamb shift from the Pauli term
    hypotheses.py shock         H11: a push faster than sound: the front speed against the strength of the push
    hypotheses.py stop          H12: the push stops: the front slows toward the speed of sound
    hypotheses.py whip          H13: a whip as a row of ever lighter balls
    hypotheses.py lightwhip     H14: the whip for waves: a tapered string, and light in a narrowing guide
    hypotheses.py squeeze       H15: light and a ball squeezed between two walls: frequency x length kept
    hypotheses.py shorten       H16: a pendulum whose string is pulled in: energy over frequency kept if slow
    hypotheses.py jumps         H17: the nuclear charge changed suddenly or slowly: jump, shake-off, or stay
    hypotheses.py timing        H18: the moment of a sudden change matters only if the electron moves (1s + 2s)
    hypotheses.py kick          H19: a kick to the nucleus: the direction matters for 2p, not for 1s
    hypotheses.py spin_turn     H20: a field turned fast flips the spin with sin^2(theta/2), slowly not at all
    hypotheses.py zeno          H21: a driven two-level system checked N times stays put (Zeno)
    hypotheses.py echo          H22: a flip at tau gathers spread-out spins again at 2 tau (spin echo)
    hypotheses.py zeno_atom     H23: checks during a slow change of the nucleus keep the electron in place
    hypotheses.py landau_zener  H24: levels crossing at rate v: jump with exp(-2 pi g^2 / v)
    hypotheses.py anti_zeno     H25: checks at the right rate speed decay up (anti-Zeno)
    hypotheses.py rydberg       H26: a Rydberg wave packet orbits, spreads, splits and comes back
    hypotheses.py echo_diffusion H27: the echo of diffusing spins falls as exp(-(2/3) D k^2 tau^3)
    hypotheses.py zeno_tunnel   H28: checks stop tunnelling in a double well
    hypotheses.py fermi_ulam    H29: a ball between a fixed and a shaking wall: bounded or not
    hypotheses.py refraction    H30-H31: the index of refraction from electrons shaken by the light; birefringence
    hypotheses.py front         H32: the first front never outruns light, even where n < 1
    hypotheses.py slow_light    H33: a pulse near the spring frequency moves at c / n_g
    hypotheses.py kramers_kronig H34: the absorption alone gives the refraction (causality)
    hypotheses.py bragg         H35: sheets of electrons half a wavelength apart turn light back
    hypotheses.py faraday       H36: a magnetic field along the beam turns the polarisation
    hypotheses.py harmonics     H37: stiffening springs give light at 3 omega and an index that depends on the light
    hypotheses.py orbit_timing  H18b: the charge drops while an orbiting packet is near or far: torn loose or not
    hypotheses.py zeno_leak     H28b: the leak after one check: sqrt(dt) for a sharp cut, dt^2 for a well-state check
    hypotheses.py massive_light H38: light in a sea of free electrons behaves as a particle of mass wp
    hypotheses.py vacuum_light  H39: the vacuum as a medium (Euler-Heisenberg): head-on light 4x a static field, same-way light nothing
    hypotheses.py resampling    the population redrawn every step (old) against systematic resampling (new)
    hypotheses.py light_on_light H40: light on light in the vacuum: head-on a phase shift, the same way none
    hypotheses.py disorder      H44: sheets at random spacings stop light at every frequency (Anderson)
    hypotheses.py mass_ramp     H41: light in a plasma ramp turns like a ball rolling up a hill (mass that grows with x)
    hypotheses.py freed_energy  H42: the energy of the torn-loose part depends on where in the orbit the change came
    hypotheses.py bloch         H43: an electron in a crystal pushed by a constant force swings instead of speeding up
    hypotheses.py resampling_scaling H45: the old rule's bias against walkers and step (1000 walkers)
    hypotheses.py zitter        H46: drift and trembling of a Dirac particle share c: v^2 + (1/gamma)^2 = 1
    hypotheses.py dirac_budget  H46: the Dirac 1s energy is mc^2/gamma at the Bohr speed; muonic lead
    hypotheses.py mass_numerology  mass ratios against chance: 3/(2 alpha), Nambu's half-units, Koide; hbar/mc for several particles
    hypotheses.py chirality     H47: always at c, turned around at the rate of the mass
    hypotheses.py yukawa        H48: the range of a force is 1 / mass of its carrier
    hypotheses.py parked_energy H49: the speed light lacks in matter is energy parked in the vibrating electrons
    hypotheses.py kink          H50: a twist in a chain of pendulums obeys relativity with the chain's wave speed
    hypotheses.py pair_creation H51: a particle not turned by its mass = Landau-Zener = Schwinger's exponent; Zener breakdown in a chain
    hypotheses.py wave_virial   H52: electric + springs = magnetic + motion in a travelling wave
    hypotheses.py koide         Koide's relation as one angle: theta = 2/9?, quarks, running masses
    hypotheses.py proton_radius the proton's radius = 4.00 hbar/mc: history, other particles, chance, a model
    hypotheses.py nambu_all     Nambu's half-units of 70 MeV on every hadron in the PDG table
    hypotheses.py dead_or_alive every near-miss against today's errors
    hypotheses.py breather_clock H53: a pulsating pair in the pendulum chain is a clock that runs slow when it moves
    hypotheses.py zeno_leak_fine H28b again: why the sharp check leaks as dt^0.6, not dt^0.5
    hypotheses.py mass_free     H54: which frequencies forget the mass (pendulum, atom, molecule)
    hypotheses.py same_energy_same_period  H55: orbits of one energy take one time, whatever their shape
    hypotheses.py collision_lines  H56: collisions narrow the Doppler line (D k^2) and broaden the swing's own
    hypotheses.py what_sets_distance  H57: the shell and the orbital rotation set the distance; the spin barely
    hypotheses.py metals        H58: light with mass in real metals: ultraviolet edge of the alkalis, depth in superconductors
    hypotheses.py freed_ensemble H42 again: a classical ensemble for the freed part's energy
    hypotheses.py critical_charge H59: the charge at which the Dirac ground state reaches -mc^2
    hypotheses.py twin_clocks   H60: the twin paradox with two clocks in the pendulum chain
    hypotheses.py bound_line    H61: an atom on a spring keeps the share exp(-k^2 sigma^2) of its line sharp
    hypotheses.py gap_threshold H62: a chain shaken below its mass gap lets energy in only above a threshold, as particles
    hypotheses.py kink_diffusion H63: a twist in a warm chain diffuses with D = T / (M g)
    hypotheses.py plate_sync    H64: self-driven pendulums on a movable plate fall into step below a plate mass
    hypotheses.py spins_in_step H65: spins on a lattice agree below T_c = 2.269 (Onsager, Yang)
    hypotheses.py in_step_shines H66: N charges in step lose energy N times faster; out of step they keep it (dark state)
    hypotheses.py freed_scaling H42: does the gap between waves and the classical ensemble close for a more classical packet?
    hypotheses.py transmon      H67: the superconducting qubit is the quantum pendulum; charge sensitivity falls exponentially
    hypotheses.py shapiro       H68: a driven junction locks to the drive (Shapiro steps): a frequency fixes a voltage
    hypotheses.py bell          H69: Bell's inequality: instructions give |S| <= 2, the spin-0 pair 2 sqrt 2
    hypotheses.py far_apart     H70: swingers a distance apart: the delay d / c decides between in step and opposite step; light held between two charges
    hypotheses.py jump_is_a_swing H71: a quantum jump is a swing of the charge cloud; its light by Larmor gives the decay rate, except for a fully excited atom
    hypotheses.py pulses_in_step H72: pulses that hit or miss a turning spin; spin echo as a memory in the timing
    hypotheses.py pairing_gap   H73: the superconducting gap: 2 gap / T_c -> 3.528 whatever the attraction
    hypotheses.py pairs_on_a_ring H74: two attracting electrons on a ring: the energy repeats with flux h / 2e
    hypotheses.py grover        H75: Grover's search as a rotation: (pi / 4) sqrt N steps
    hypotheses.py ghz           H76: three spins (GHZ): instructions fail in every run
    hypotheses.py two_turns     H77: a spin turned once round has changed sign; back only after two turns
    hypotheses.py aharonov_bohm H78: a flux through a ring changes what gets through, with no field on the path
    hypotheses.py casimir       H79: two walls attract because fewer modes fit between them: -pi / (24 d)
    hypotheses.py qubit_limits  H80: the qubit's loss of phase from stray charge (Bessel), and the spill into the third level against the flip time
    hypotheses.py two_alike     H81: two alike at a mirror leave together (bosons) or apart (fermions); light out of step bunches
    hypotheses.py plate_memory  H82: a magnetic plate keeps a bit written by a pulse above a threshold; a copper plate keeps its currents for milliseconds
    hypotheses.py atom_and_field H83: atom and field as one thing: a fully excited atom decays exponentially without ever swinging
    hypotheses.py localisation_length H84: the localisation length in a disordered chain against W^2 / (24 (4 - E^2))
    hypotheses.py hall_plateau  H85: the Hall conductance of a filled band is a whole number (a winding), also on a spoiled lattice
    hypotheses.py condensation  H86: bosons in a bowl: the share 1 - (T / T_c)^3 in the lowest state
    hypotheses.py delay_line_memory H87: a memory made of a signal in transit: lost in a few passes if fed back as it is, kept if decided and written afresh
    hypotheses.py plate_channels H88: how many independent signals cross a plate: N for N cables up to two per wavelength of rim, never N^2
    hypotheses.py pass_through  H89: a twist and a counter-twist pass through each other unchanged, each moved ahead by 2 sqrt(1 - v^2) ln(1 / v)
    hypotheses.py two_junctions H90: two junctions in a ring: the largest current is 2 |cos(pi F)|, a ruler for flux in units of h / 2e
    hypotheses.py coincidence_memory H91: charge stored where two pulses meet (a threshold): written and read by timing; N + N lines, N x N cells
    hypotheses.py focus_by_timing H92: N cables round a plate timed to meet at a point: a spot 0.36 wavelengths across anywhere; about N^2 / (4 pi) cells one at a time
    hypotheses.py read_by_focus H93: reading the plate of H92 cell by cell with the same timing; stray signals from the other written cells
    hypotheses.py read_by_peak  H94: reading by the peak itself: written cells that answer in proportion, as the square, or above a threshold
    hypotheses.py few_cables    H95: two or three cables: one frequency hits many places at once; three short pulses meet in one point
    hypotheses.py isotope_effect H96: T_c ~ M^(-1/2), and less when the electrons' own repulsion counts: a = (1/2)(1 - (mu*/(lam - mu*))^2)
    hypotheses.py anomalous_moment H97: the electron's extra magnetism alpha / 2 pi from the one-quantum loop, the matrix algebra done numerically
    hypotheses.py block_3d      H98: timed pulses of sound in a block: four shells meet in a point; cells = volume / width^3; echoes from the faces
    hypotheses.py waves_in_metal H99: electric pulses inside a conductor seep in and die near the surface; skin depths of real metals
    hypotheses.py one_cable_echoes H100: one cable and a closed plate's own echoes: the recording played backwards piles up at the target
    hypotheses.py matched_walls H101: an earthed wall sends everything back; a matched one swallows what comes straight at it; how weak the block's echoes must be
    hypotheses.py drain_the_pool H102: what is left sloshes like waves in a pool; matched drains on part of the edge empty it as exp(-t / tau), tau = pi A / (c a D)
    hypotheses.py funnel        H103: a funnel into a cable: passes a wave that comes straight in if it narrows gently; does not squeeze sloshing waves into a narrow cable
    hypotheses.py plate_memory_demo H104: the whole chain with real waves: sixteen cells written by four timed pulses and read back by the peak
    hypotheses.py plate_memory_limits H105: the plate of H104 with the cells closer together and with timing errors
    hypotheses.py two_state_element H106: the storing material as an actual two-state element pushed by the arriving pulse: thresholds, the way back, rattling
    hypotheses.py stretched_pulses H107: pulses that spread, sent stretched so that they are short only at the target: three cables then suffice
    hypotheses.py critical_field H108: the critical field from the gap's entropy, B_c^2 / (mu_0 gamma T_c^2) = 0.473, against eight metals
    hypotheses.py writes_in_a_stream H109: the writes of H104 sent as a stream, the quartets following each other in the plate
    hypotheses.py stream_with_more_cables H110: what spoils the stream (three strong pulses), and eight or twelve cables with the threshold at the same share
    hypotheses.py one_signed_pulses H111: the stream of H110 with pulses that swing one way only
    hypotheses.py wake_in_a_block H112: what a one-signed pulse leaves behind it in a plate and in a block
    hypotheses.py stream_in_a_block H113: a stream of writes in the block, one-signed against two-signed pulses
    hypotheses.py stream_with_many_senders H114: the stream in the block with 26 senders
    hypotheses.py senders_like_an_array H115: the stream in the block with 98 senders
    hypotheses.py echoes_in_the_stream H116: the stream of H115 with echoes from the block's faces
    hypotheses.py plate_threshold_share H117: the plate's stream with the threshold at 0.6 of the sum
    hypotheses.py reading_in_a_stream H118: reading in a stream, the array listening the way it sends
    hypotheses.py magnet_as_the_element H119: a magnetic grain as the storing element; a free spin for comparison
    hypotheses.py sound_and_a_bias_field H120: strain pulses lower a magnetic grain's threshold, a weak steady field chooses the direction
    hypotheses.py grains_in_the_stream H121: magnetic grains following their equation of motion in the stream of H115
    hypotheses.py adiabatic_coefficient H122: what sets 0.4842: the cloud following the nuclei, from the electron's wave function in H2+
    hypotheses.py reading_the_grains H123: reading magnetic grains in a stream: a grain against the field leans further and answers with sound
    hypotheses.py push_without_pull H124: a sender that ends at rest sends as much pull as push; a large sender spreads the pull thin
    hypotheses.py grains_and_heat H125: heat against the grains: the hump in the steady field, crossing rates, grain size for keeping, reading and writing
    hypotheses.py cells_of_many_grains H126: cells of many grains with a spread of holds, in the writing stream
    hypotheses.py whole_chain_with_grains H127: write, read, erase and read again with magnetic grains in one block
    hypotheses.py strays_by_senders_and_places H128: the worst stray with ten times the places, and with 218 senders
    hypotheses.py reading_again H129: misreads cured by reading in three orders, or by reads further apart
    hypotheses.py sound_needed  H130 (estimate): stress, energy and speed for two magnetostrictive alloys
    hypotheses.py lasting_stream_many_places H131: the lasting stream (a write every 6 or 3 pulse lengths) against 5000 places
    hypotheses.py listener_who_knows H132: a listener who works out each cell's expected answer from what was sent
    hypotheses.py reduced_mass_first H133: the light particle's reduced mass first (prints H122's tables, then its own)
    hypotheses.py lag_of_the_cloud H134: the cloud's lag behind the nuclei computed from the light particle's other states (prints H122 and H133 first)
    hypotheses.py second_order_whole H135: the standing and mixed parts of the second order (prints H122, H133, H134 first)
    hypotheses.py lag_denominators H136: the nuclei's energy in the lag's denominators, first correction (prints H122, H133 to H135 first)
    hypotheses.py tritium_ion_foretold H137: the T2+ levels foretold from the whole chain (prints H122, H133 to H136 first)
    hypotheses.py tritium_ladder_finer_curve H137, third part: the T2+ ladder with the curve computed every 0.1 out to R = 7
    hypotheses.py unequal_nuclei H138: DT+ by the chain with the reduced nuclear mass and one term in closed form for the nuclei being unlike
    hypotheses.py unlike_standing_part H139: the standing and mixed parts of the unlike term for HD+ and DT+
    hypotheses.py ladders_against_the_line H140: the ladders of H2+, D2+ and HD+ against the T2+ line
    hypotheses.py ladders_finer_curve H140, second part: the same with the curve computed every 0.05 in R
    hypotheses.py ladders_other_cut H140, third part: the same with another limit for dropping near-dependent Gaussians
    hypotheses.py ladders_tighter_cut H140, fourth part: the same keeping more of the Gaussians (limits 1e-11 and 1e-12)
    hypotheses.py unlike_denominators H141: the nuclei's energy in the unlike term's denominators (HD+), with the tighter limit
    hypotheses.py standing_part_fault H142: the standing part with one count of Gaussians kept across each difference, under three limits
    hypotheses.py unlike_up_the_ladder H143: HD+ up to v = 19 against the T2+ line from 30 levels
    hypotheses.py standing_denominator H144: the nuclei's energy in the standing part's denominator, up the HD+ ladder
    hypotheses.py standing_part_same_space H142, second part: the same combinations of Gaussians kept across each difference
    hypotheses.py unlike_muonic_foretold H145: pd-mu, pt-mu and dt-mu foretold from the chain and the unlike term
    hypotheses.py two_curves_together H146: the even and the odd curve solved together for pd-mu, pt-mu, dt-mu (with HD+ as the check)
    hypotheses.py odd_curve_own_term H147: the odd cloud's own <-grad_R^2> on the odd curve, then the two curves together
    hypotheses.py two_curves_up_the_ladder H148: the two curves together for HD+ v = 0 to 19 against the line
    hypotheses.py two_curves_other_limit H148, second part: the same with the limit for linear dependence at 1e-11
    hypotheses.py other_odd_states_moving H149: the other odd states' moving part with the nuclei's energy in its denominators
    hypotheses.py two_curves_dt H150: the two curves together for DT+ v = 0 to 12 against the line
    hypotheses.py third_curve_first_look a first look for the test after H149: the second odd state's part of the standing sum
    hypotheses.py whole_at_once H151: the whole three-body problem solved at once in the chain's Gaussians (no series), as a referee for the chain
    hypotheses.py whole_other_settings H151, second part: the direct solution under other steps, grid ends and limits
    hypotheses.py mass_ladder   H152: made-up heavier nuclei: the chain's excess over the direct solution against 1 / M
    hypotheses.py like_remainders H153: what the chain is left with for like nuclei (pp-mu, dd-mu, tt-mu): the direct solution taken apart
    hypotheses.py first_order_stage H154: why the chain's first-order stage and the direct solution's lowest state alone differ (pp-mu, dd-mu, tt-mu)
    hypotheses.py stiffness_from_the_grains H155: the grains make the block softer, unlike for written and unwritten: what it does to the timed pulses
    hypotheses.py size_of_the_spot H156: how large a spot one write turns with the threshold at 0.6 of the sum: ideal threshold and real grains
    hypotheses.py spot_in_the_stream [seeds] H156, second run: the spot round all forty targets in streams with a write every 1, 3 and 6 pulse lengths
    hypotheses.py burst_from_a_turning_grain H157: the sound a clump of grains sends as it turns, and whether it turns the neighbouring cell
    hypotheses.py burst_parts   H157: the burst cut in two (the turning itself, the ringing after), and the time step halved
    hypotheses.py reading_close_cells [seeds] H158: reading cells 2 to 6 pulse widths apart on a lattice: four listeners, two laws for the sound
    hypotheses.py older_reads_as_it_comes H159: the reading streams of H123, H127, H129, H132 read again with the sound as it comes
    hypotheses.py noise_in_the_listening H160: noise in every listener's record, three kinds of sensor: how much each listener stands
    hypotheses.py thermal_noise_of_the_block H161: the block's own heat as noise at the listeners against a cell's answer (an estimate)
    hypotheses.py unlike_grains_against_the_heat H162: a clump of many unlike grains (hold, tilt, size) read against the block's heat
    hypotheses.py sensor_noise_against_heat H164: real sensors' own noise against the block's heat, in the reading's band
    hypotheses.py more_listeners H163: more listeners (98 to 2402) on the faces: the others' part and the noise stood
    hypotheses.py how_well_the_listener_knows H165: how well the listener who knows must know the block, the grain and the clock
    hypotheses.py grains_of_one_clump H166: grains of one clump acting on each other (magnets and sound): does the clump turn as one
    hypotheses.py writing_and_reading_together H167: writes and reads in one stream: does writing spoil reading, does reading move cells
    hypotheses.py burst_from_a_clump H168: a clump not small against the wavelength: its read answer at the array and its burst at a neighbour
    hypotheses.py clump_turning_times H168: when each grain of a ball turns under the focused write (a probe)
    hypotheses.py long_pull_in_the_lasting_stream H169: the push with a long weak pull (H124) in the lasting stream
    hypotheses.py uneven_cells_and_the_timing H170: cells that differ by a few per cent: what the senders' sum loses
    hypotheses.py lasting_stream_thousands_of_writes H171: a lasting stream of 4000 writes, 98 and 218 senders
    hypotheses.py transport     H8-H10: spreading of the heavy ball in time, the cage, Green-Kubo

Each prints what it finds; nothing is fitted to the references.
"""
import sys
import time

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

import diffusion_mc
import mesh_ci
import three_body as tb

D2_PUBLISHED = -0.5987887843308   # D2+ (v = 0, N = 0), Taylor, Yan, Dalgarno and Babb 1998 (arXiv:physics/9811043), table 2


# ---------------------------------------------------------------- H1 -------------------------------------------------------------

def masses(quiet=False):
    say = (lambda *a, **k: None) if quiet else print
    """Our own curve (two basis sizes, to see how much of the small H2+ / D2+ corrections is the
    curve's error) and vibration; published energies from the references in three_body.SYSTEMS."""
    rows = [("ppμ", tb.M_P / tb.M_MU, tb.SYSTEMS["ppμ"][2]), ("ddμ", tb.M_D / tb.M_MU, tb.SYSTEMS["ddμ"][2]),
            ("ttμ", tb.M_T / tb.M_MU, tb.SYSTEMS["ttμ"][2]), ("H2+", tb.M_P, tb.SYSTEMS["H2+"][2]), ("D2+", tb.M_D, D2_PUBLISHED)]
    from scipy.interpolate import CubicSpline
    grid = np.concatenate([np.arange(0.2, 4.0, 0.1), np.arange(4.0, 12.01, 0.5)])
    curves = {}
    for label, n_exp, n_cen in (("basis 10 x 9", 10, 9), ("basis 13 x 15", 13, 15)):
        spline = CubicSpline(grid, [tb.light_energy(R, n_exp, n_cen) + 1 / R for R in grid])
        tail = (spline(12.0) + 0.5) * 12.0 ** 4
        curves[label] = lambda r, s=spline, t=tail: np.where(r < 0.2, 1 / r - 2.0, np.where(r > 12.0, -0.5 + t / r ** 4, s(np.clip(r, 0.2, 12.0))))
        r_min = float(spline.derivative().roots()[0])
        say(f"{label}: lowest at R = {r_min:.4f}, U = {float(spline(r_min)):.7f}", flush=True)
    say("\nsystem   M/m        nuclei at rest   published        (published - at rest) / (m/M)   [larger basis]")
    out = {}
    for name, M, published in rows:
        e = {k: tb.vibration(U, M)[0] for k, U in curves.items()}
        ratio = {k: (published - v) * M for k, v in e.items()}
        out[name] = ratio["basis 13 x 15"]
        say(f"{name:6s}  {M:9.3f}   {e['basis 10 x 9']:.7f}       {published:.7f}       {ratio['basis 10 x 9']:.3f}   [{ratio['basis 13 x 15']:.3f}]", flush=True)
    c = out["H2+"]
    e_d = tb.vibration(curves["basis 13 x 15"], tb.M_D)[0] + c / tb.M_D
    say(f"\nD2+ predicted from the H2+ coefficient {c:.3f}: {e_d:.7f}, published {D2_PUBLISHED:.7f}, "
          f"difference {1e6 * (e_d - D2_PUBLISHED):+.2f} micro-units of a correction of {1e6 * c / tb.M_D:.1f}")
    # the curve is not converged at the level of these corrections: an offset d of the curve shifts every ratio by d M.
    # H2+ and D2+ together give both the coefficient and the offset, with no outside number
    y1, y2 = out["H2+"] / tb.M_P, out["D2+"] / tb.M_D
    coef = (y1 - y2) / (1 / tb.M_P - 1 / tb.M_D)
    offset = y1 - coef / tb.M_P
    say(f"H2+ and D2+ together: coefficient {coef:.3f}, our curve {-1e6 * offset:+.1f} micro-units too high "
          f"(so its lowest point would be {-0.6026088 + offset:.7f}); the muonic ratios move by less than {abs(offset) * 27:.4f}")
    return out, coef, offset


def scaling():
    """H6: fit c = c_inf - b sqrt(m/M) to the three muonic ions only, then predict the heavy pair."""
    out, coef, offset = masses(quiet=True)
    names = ("ppμ", "ddμ", "ttμ")
    Ms = {"ppμ": tb.M_P / tb.M_MU, "ddμ": tb.M_D / tb.M_MU, "ttμ": tb.M_T / tb.M_MU, "H2+": tb.M_P, "D2+": tb.M_D}
    x = np.array([1 / np.sqrt(Ms[n]) for n in names])
    y = np.array([out[n] - offset * Ms[n] for n in names])      # the curve's offset taken out (it barely matters here)
    slope, c_inf = np.polyfit(x, y, 1)
    res = y - (c_inf + slope * x)
    print(f"fit to ppμ, ddμ, ttμ: c = {c_inf:.4f} - {-slope:.4f} sqrt(m/M); residuals " + ", ".join(f"{r:+.4f}" for r in res))
    for n in ("H2+", "D2+"):
        print(f"{n}: predicted coefficient {c_inf + slope / np.sqrt(Ms[n]):.4f}; from our curve with its offset taken out {out[n] - offset * Ms[n]:.4f}")
    print(f"(H2+ and D2+ fitted together, assuming no sqrt term between them: {coef:.4f})")


# ---------------------------------------------------------------- H2 -------------------------------------------------------------

def spread_of_guess(far):
    """Spread of the local energy of the positronium guess exp((-r/2 + far r^2) / (1 + r)), by quadrature."""
    from scipy.integrate import quad
    a, b, c = -0.5, 1.0, far

    def parts(r):
        q = 1 + b * r
        top = a + 2 * c * r + b * c * r * r
        u, u1, u2 = (a * r + c * r * r) / q, top / q ** 2, 2 * c / q - 2 * b * top / q ** 3
        return u, -(u2 + 2 * u1 / r + u1 * u1) - 1 / r

    weight = lambda r: np.exp(2 * parts(r)[0]) * r * r
    norm = quad(weight, 0, np.inf, limit=400)[0]
    mean = quad(lambda r: weight(r) * parts(r)[1], 0, np.inf, limit=400)[0] / norm
    square = quad(lambda r: weight(r) * parts(r)[1] ** 2, 0, np.inf, limit=400)[0] / norm
    return float(np.sqrt(max(square - mean * mean, 0.0)))


def population():
    """Positronium (exact -1/4), four guesses, four sizes of population, the same duration (2000 units
    of 4, 400 000 steps) for every run; a first version gave every run the same number of walker-steps,
    which left the large populations too short. If bias = c sigma^2 / N, the last column is the same everywhere."""
    print("slope far   spread   walkers   energy - exact (milli)    bias * walkers / spread^2", flush=True)
    for far in (-1.0, -0.7, -0.35, -0.25):
        s = spread_of_guess(far)
        for walkers in (300, 1000, 3000, 10000):
            t0 = time.time()
            e, err, _ = diffusion_mc.particles_energy((1, 1), (-1, 1), {(0, 1): (-0.5, 1.0, far)}, 0.02, 2.0, 4.0, walkers=walkers,
                                                      duration=2000.0, seed=11)
            bias = e + 0.25
            print(f"{far:+.2f}     {s:.4f}   {walkers:6d}    {1e3 * bias:+7.3f} ± {1e3 * err:.3f}          "
                  f"{bias * walkers / s ** 2:+.3f} ± {err * walkers / s ** 2:.3f}   ({time.time() - t0:.0f} s)", flush=True)


# ---------------------------------------------------------------- H3 -------------------------------------------------------------

def correlation_time(series, tau):
    """Integrated correlation time of a series from blocking: tau_int(L) = L var(block means) /
    (2 var(steps)) rises with the block length L and levels off at the correlation time. Returns
    the curve and the error of the mean from the longest blocks with at least 20 of them."""
    x = np.asarray(series, float) - np.mean(series)
    var = x.var()
    rows, L = [], 1
    while len(x) // L >= 20:
        n = len(x) // L
        b = x[:n * L].reshape(n, L).mean(1)
        rows.append((L * tau, tau * L * b.var(ddof=1) / (2 * var), b.std(ddof=1) / np.sqrt(n)))   # tau_int in time units
        L *= 2
    return rows


def correlation():
    """Energy series of the three-body systems with the drawn-in guess (3000 walkers, one step).
    Prediction: the correlation time grows with the nuclear mass, about as sqrt(M); where it is
    longer than the blocks of `_blocks`, the error that function quotes is too small."""
    U, spline = tb.curve()
    k = float(spline(float(spline.derivative().roots()[0]), 2))
    for name in ("ppμ", "ddμ", "ttμ", "H2+"):
        _, M, published, _ = tb.SYSTEMS[name]
        _, r0, sigma = tb.vibration(U, M)
        quantum = np.sqrt(k / (M / 2))
        unit = max(0.3 / quantum, 5.0)
        t0 = time.time()
        e, err, _, series = diffusion_mc.particles_energy((M, M, 1.0), (1, 1, -1), tb.guess(M, r0, sigma, 1.05, toward=0.15), 0.02, 1.5, unit,
                                                          walkers=3000, duration=400.0, seed=21, shared=(0, 1, 2, 1.05), series=True)
        rows = correlation_time(series, 0.02)
        t_int = max(r[1] for r in rows[-4:])                     # where the curve levels off (or the largest, if it does not)
        err_long = max(r[2] for r in rows[-3:])
        print(f"{name}: M = {M:.1f}, vibration period {2 * np.pi / quantum:.1f}, run {len(series) * 0.02:.0f} time units ({time.time() - t0:.0f} s)", flush=True)
        print("   block length:  " + "  ".join(f"{r[0]:8.2f}" for r in rows), flush=True)
        print("   tau_int:       " + "  ".join(f"{r[1]:8.2f}" for r in rows), flush=True)
        print(f"   correlation time about {t_int:.1f} = {t_int * quantum / (2 * np.pi):.2f} vibration periods; blocks of the quoted error "
              f"{len(series) * 0.02 / 40:.0f} to {len(series) * 0.02 / 5:.0f}; quoted error {1e3 * err:.3f}, from the longest blocks {1e3 * err_long:.3f} milli; "
              f"energy - published {1e3 * (e - published):+.3f} milli", flush=True)


# ---------------------------------------------------------------- H4 -------------------------------------------------------------
# Hydrogen with m = c = hbar = 1, distances x in bohr (x = alpha r), energy E = 1 + alpha^2 w. The nucleus is a uniform
# sphere of radius X0 bohr so that nothing is singular; the same nucleus is used at alpha = 0, so its own small effect
# drops out of the alpha^2 coefficient c = (w(alpha) - w(0)) / alpha^2 (extrapolated in alpha^2 from two values).

X0 = 1e-3


def pot(x):                                                       # V / alpha^2 and its slope
    inside = x < X0
    return (np.where(inside, -(3 - (x / X0) ** 2) / (2 * X0), -1 / x), np.where(inside, x / X0 ** 3, 1 / x ** 2))


def _match(rhs, start, end, x_m, w):
    a = solve_ivp(rhs, (1e-6, x_m), start, args=(w,), method="DOP853", rtol=1e-12, atol=1e-30).y[:, -1]
    b = solve_ivp(rhs, (end[0], x_m), end[1](w), args=(w,), method="DOP853", rtol=1e-12, atol=1e-30).y[:, -1]
    return (a[0] * b[1] - a[1] * b[0]) / np.hypot(*a) / np.hypot(*b)


def klein_gordon(n, l, alpha):
    """u'' + [2(w - V) + alpha^2 (w - V)^2 - l(l+1)/x^2] u = 0 (spin 0)."""
    def rhs(x, y, w):
        V, _ = pot(x)
        return [y[1], -(2 * (w - V) + alpha ** 2 * (w - V) ** 2 - l * (l + 1) / x ** 2) * y[0]]
    x_max = 35.0 * n * n
    end = (x_max, lambda w: [1e-12, -1e-12 * np.sqrt(-2 * w)])
    s = 1e-6
    return brentq(lambda w: _match(rhs, [s ** (l + 1), (l + 1) * s ** l], end, n * n * 1.0, w), -0.6 / n ** 2, -0.4 / n ** 2, xtol=1e-14)


def dirac(n, kappa, alpha, a=0.0):
    """Radial Dirac with the small component F = (alpha / 2) H:
       G' = -(kappa/x) G - p G + (1 + alpha^2 (w - V) / 2) H,   H' = (kappa/x) H + p H - 2 (w - V) G,
    p = (a alpha^2 / 2) dV/dx the Pauli term of an anomalous moment a (g = 2 (1 + a) for one sign
    convention of a; the test below does not depend on which)."""
    def rhs(x, y, w):
        V, dV = pot(x)
        p = 0.5 * a * alpha ** 2 * dV
        return [-(kappa / x) * y[0] - p * y[0] + (1 + 0.5 * alpha ** 2 * (w - V)) * y[1], (kappa / x) * y[1] + p * y[1] - 2 * (w - V) * y[0]]
    s = 1e-6
    start = [s ** (-kappa), 0.0] if kappa < 0 else [s ** (kappa + 1), (2 * kappa + 1) * s ** kappa]
    x_max = 35.0 * n * n
    end = (x_max, lambda w: [1e-12, -1e-12 * (np.sqrt(-2 * w) - kappa / x_max)])
    return brentq(lambda w: _match(rhs, start, end, n * n * 1.0, w), -0.6 / n ** 2, -0.4 / n ** 2, xtol=1e-14)


def coefficient(solve, *args, alphas=(0.02, 0.01)):
    w0 = solve(*args, 0.0)
    c = [(solve(*args, al) - w0) / al ** 2 for al in alphas]
    return (4 * c[1] - c[0]) / 3, w0                             # c(alpha) = c + O(alpha^2)


def mass_velocity(n, l, w0):
    """-<(w - V)^2> / 2 in the nonrelativistic state (the p^4 term), by integrating the state out and in."""
    def rhs(x, y):
        V, _ = pot(x)
        return [y[1], -(2 * (w0 - V) - l * (l + 1) / x ** 2) * y[0]]
    x_m, x_max = n * n * 1.0, 35.0 * n * n
    s = 1e-6
    a = solve_ivp(rhs, (s, x_m), [s ** (l + 1), (l + 1) * s ** l], method="DOP853", rtol=1e-12, atol=1e-30, dense_output=True)
    b = solve_ivp(rhs, (x_max, x_m), [1e-12, -1e-12 * np.sqrt(-2 * w0)], method="DOP853", rtol=1e-12, atol=1e-30, dense_output=True)
    scale = a.y[0, -1] / b.y[0, -1]
    xs1, xs2 = np.geomspace(s, x_m, 200001), np.linspace(x_m, x_max, 200001)
    u1, u2 = a.sol(xs1)[0], b.sol(xs2)[0] * scale
    f = lambda xs, u: np.trapezoid(u * u * (w0 - pot(xs)[0]) ** 2, xs)
    norm = np.trapezoid(u1 * u1, xs1) + np.trapezoid(u2 * u2, xs2)
    return -0.5 * (f(xs1, u1) + f(xs2, u2)) / norm


def darwin():
    print("alpha^2 coefficient of the energy (atomic units, alpha^2 x hartree); prediction: spin 0 = mass-velocity, "
          "spin 1/2 s states = mass-velocity + 1/(2 n^3)", flush=True)
    print("state   mass-velocity   Klein-Gordon   Dirac      Dirac - mass-velocity   1/(2n^3)")
    for n, l, kappa in ((1, 0, -1), (2, 0, -1), (2, 1, 1), (2, 1, -2)):
        kg, w0 = coefficient(klein_gordon, n, l)
        mv = mass_velocity(n, l, w0)
        d, _ = coefficient(dirac, n, kappa)
        name = f"{n}{'sp'[l]}{'1/2' if abs(kappa) == 1 else '3/2'}"
        print(f"{name:7s} {mv:+.6f}      {kg:+.6f}      {d:+.6f}   {d - mv:+.6f}               {1 / (2 * n ** 3) if l == 0 else 0:.6f}", flush=True)
    print("\nWith an anomalous moment a (Pauli term). Prediction (Khriplovich et al.): the contact term of 2s and the "
          "fine-structure splitting 2p3/2 - 2p1/2 change by the same factor, so both vanish at the same a (g = 1)", flush=True)
    print("a        contact term 2s (Dirac - mass-velocity)   splitting 2p3/2 - 2p1/2   ratio to a = 0: contact, splitting")
    _, w0 = coefficient(klein_gordon, 2, 0)
    mv = mass_velocity(2, 0, w0)
    base = None
    for a in (0.0, -0.5, -0.25, 0.25, 0.5):
        contact = coefficient(lambda n, k, al: dirac(n, k, al, a), 2, -1)[0] - mv
        split = coefficient(lambda n, k, al: dirac(n, k, al, a), 2, -2)[0] - coefficient(lambda n, k, al: dirac(n, k, al, a), 2, 1)[0]
        base = base or (contact, split)
        print(f"{a:+.2f}    {contact:+.6f}                                  {split:+.6f}                  {contact / base[0]:+.4f}, {split / base[1]:+.4f}", flush=True)


# ---------------------------------------------------------------- H5 -------------------------------------------------------------

def ring(M=20.0, lights=41, rings=2000, events=40000, seed=31, two_masses=False):
    """One heavy ball (mass M) and `lights` light balls on rings of length lights + 1, elastic
    collisions computed exactly, event by event, every ring at once. The heavy ball always meets
    the same two neighbours (order is kept on a line), mass 1. With two_masses the others
    alternate 1 and 2, so that light balls also share energy among themselves (equal masses only
    swap velocities). The heavy ball starts at rest, the light ones with temperature 1.
    Prediction of the fresh-partner model: the heavy velocity keeps a share rho = (M-1)/(M+1) per
    collision, correlation rho^j after j collisions, and its mean energy reaches that of a light ball."""
    rng = np.random.default_rng(seed)
    N = lights + 1
    m = np.ones(N)
    m[0] = M
    if two_masses:
        m[2:N - 1:2] = 2.0                                       # indices 1 and N-1 (the neighbours) stay at mass 1
    L = float(N)
    x = np.sort(rng.uniform(0, L, (rings, N)), axis=1)
    v = rng.normal(size=(rings, N)) / np.sqrt(m)
    v[:, 0] = 0.0
    v -= (v * m).sum(1, keepdims=True) / m.sum()                 # no drift of the ring as a whole
    rows = np.arange(rings)
    t = np.zeros(rings)
    heavy_v = [[] for _ in range(rings)]
    energy_h, energy_l, clock = np.zeros(rings), np.zeros(rings), np.zeros(rings)
    rho = (M - 1) / (M + 1)
    for step in range(events):
        gap = np.empty_like(x)
        gap[:, :-1] = x[:, 1:] - x[:, :-1]
        gap[:, -1] = x[:, 0] + L - x[:, -1]
        close = np.empty_like(v)
        close[:, :-1] = v[:, :-1] - v[:, 1:]
        close[:, -1] = v[:, -1] - v[:, 0]
        dt_all = np.where(close > 0, np.maximum(gap, 0) / np.where(close > 0, close, 1), np.inf)
        i = dt_all.argmin(1)
        dt = dt_all[rows, i]
        if step > events // 2:                                   # time averages over the second half
            energy_h += 0.5 * M * v[:, 0] ** 2 * dt
            energy_l += (0.5 * m[1:] * v[:, 1:] ** 2).mean(1) * dt
            clock += dt
        x += v * dt[:, None]
        t += dt
        j = (i + 1) % N
        m1, m2, u1, u2 = m[i], m[j], v[rows, i], v[rows, j]
        v[rows, i] = ((m1 - m2) * u1 + 2 * m2 * u2) / (m1 + m2)
        v[rows, j] = ((m2 - m1) * u2 + 2 * m1 * u1) / (m1 + m2)
        hit = np.nonzero((i == 0) | (j == 0))[0]
        for r in hit:
            heavy_v[r].append(v[r, 0])
    seqs = [np.array(h[len(h) // 2:]) for h in heavy_v]          # the second half, after the heavy ball has warmed up
    count = min(len(s) for s in seqs)
    V = np.array([s[:count] for s in seqs])
    V -= V.mean()
    c0 = (V * V).mean()
    print(f"M = {M}, {lights} light balls{' (masses 1 and 2)' if two_masses else ''}, {rings} rings, {events} events each, "
          f"{count} collisions of the heavy ball per ring used", flush=True)
    eh, el = np.sum(energy_h) / np.sum(clock), np.sum(energy_l) / np.sum(clock)
    # equal sharing with the total momentum held at zero: ball i has <m v^2 / 2> = (1 - m_i / total) T / 2
    total = m.sum()
    T = 2 * el / np.mean(1 - m[1:] / total)
    print(f"  mean energy over time, second half: heavy {eh:.4f}, light {el:.4f}; equal sharing at fixed total momentum "
          f"gives heavy {(1 - M / total) * T / 2:.4f} for this light value", flush=True)
    lags = (1, 2, 5, 10, 20, 40, 80)
    print("  collisions j:           " + "  ".join(f"{j:6d}" for j in lags), flush=True)
    print("  correlation measured:   " + "  ".join(f"{(V[:, j:] * V[:, :-j]).mean() / c0:6.3f}" for j in lags), flush=True)
    print("  fresh partners, rho^j:  " + "  ".join(f"{rho ** j:6.3f}" for j in lags), flush=True)
    W = fresh(M, len(lags) and 400, seed)
    print("  fresh, rate-weighted:   " + "  ".join(f"{(W[:, j:] * W[:, :-j]).mean() / (W * W).mean():6.3f}" for j in lags), flush=True)


def fresh(M, collisions, seed, walkers=20000):
    """Heavy velocities after successive collisions with fresh light partners (mass 1, temperature 1)
    met at the rate |V - v|, as in a gas: a partner coming towards the heavy ball is met more often."""
    rng = np.random.default_rng(seed + 1)
    V = rng.normal(size=walkers) / np.sqrt(M)
    out = np.empty((walkers, collisions))
    for k in range(collisions):
        v = np.empty(walkers)
        todo = np.arange(walkers)
        while len(todo):
            cand = rng.normal(size=len(todo))
            rate = np.abs(V[todo] - cand)
            ok = rng.uniform(size=len(todo)) * (np.abs(V[todo]) + 8.0) < rate
            v[todo[ok]] = cand[ok]
            todo = todo[~ok]
        V = ((M - 1) * V + 2 * v) / (M + 1)
        out[:, k] = V
    return out - out.mean()


def lamb():
    """H7: the Pauli term with g - 2 = alpha / pi. In our sign convention a = +1/2 gave g = 1, so
    g = 2 (1 - a) and a = -alpha / (2 pi). The shift of 2s minus that of 2p1/2, in MHz."""
    from electron_picture import ALPHA, HARTREE_HZ
    a = -ALPHA / (2 * np.pi)
    c = {}
    for name, n, kappa in (("2s", 2, -1), ("2p1/2", 2, 1)):
        c[name] = [coefficient(lambda n_, k, al, aa=aa: dirac(n_, k, al, aa), n, kappa)[0] for aa in (0.0, a, -0.5)]
    to_mhz = ALPHA ** 2 * HARTREE_HZ / 1e6
    for name in c:
        d, scaled = c[name][1] - c[name][0], (c[name][2] - c[name][0]) * a / -0.5
        print(f"{name}: shift {d * to_mhz:+.2f} MHz (from a = -1/2 scaled down: {scaled * to_mhz:+.2f} MHz)")
    total = ((c["2s"][1] - c["2s"][0]) - (c["2p1/2"][1] - c["2p1/2"][0])) * to_mhz
    print(f"2S1/2 - 2P1/2 from the anomalous moment: {total:+.2f} MHz (textbook tables: +68 MHz of the 1058 MHz Lamb shift)")


def heavy_in_time(M=20.0, lights=41, rings=1000, events=40000, seed=41, two_masses=False):
    """The ring of `ring`, but the heavy ball is followed in time: its velocity changes only when it is
    hit, so a record of (time, position, velocity) at each hit gives position and velocity at any time.
    Starts in equilibrium (all at temperature 1); returns a common time grid with X and V (rings x times)."""
    rng = np.random.default_rng(seed)
    N = lights + 1
    m = np.ones(N)
    m[0] = M
    if two_masses:
        m[2:N - 1:2] = 2.0
    L = float(N)
    x = np.sort(rng.uniform(0, L, (rings, N)), axis=1)
    v = rng.normal(size=(rings, N)) / np.sqrt(m)
    v -= (v * m).sum(1, keepdims=True) / m.sum()
    rows = np.arange(rings)
    t = np.zeros(rings)
    rec = [[(0.0, x[r, 0], v[r, 0])] for r in range(rings)]
    t_start = np.zeros(rings)
    for step in range(events):
        gap = np.empty_like(x)
        gap[:, :-1] = x[:, 1:] - x[:, :-1]
        gap[:, -1] = x[:, 0] + L - x[:, -1]
        close = np.empty_like(v)
        close[:, :-1] = v[:, :-1] - v[:, 1:]
        close[:, -1] = v[:, -1] - v[:, 0]
        dt_all = np.where(close > 0, np.maximum(gap, 0) / np.where(close > 0, close, 1), np.inf)
        i = dt_all.argmin(1)
        dt = dt_all[rows, i]
        x += v * dt[:, None]
        t += dt
        j = (i + 1) % N
        m1, m2, u1, u2 = m[i], m[j], v[rows, i], v[rows, j]
        v[rows, i] = ((m1 - m2) * u1 + 2 * m2 * u2) / (m1 + m2)
        v[rows, j] = ((m2 - m1) * u2 + 2 * m1 * u1) / (m1 + m2)
        for r in np.nonzero((i == 0) | (j == 0))[0]:
            rec[r].append((t[r], x[r, 0], v[r, 0]))
        if step == events // 5:                                  # a short settling first
            t_start = t.copy()
    grid = np.arange(t_start.max(), t.min(), 0.1)
    X, V = np.empty((rings, len(grid))), np.empty((rings, len(grid)))
    for r in range(rings):
        a = np.array(rec[r])
        k = np.searchsorted(a[:, 0], grid, side="right") - 1
        V[r] = a[k, 2]
        X[r] = a[k, 1] + a[k, 2] * (grid - a[k, 0])
    return grid - grid[0], X, V


def transport():
    """H8: spreading as t (normal) or sqrt(t) (single file); H9: the time of the negative dip of the
    velocity correlation grows as sqrt(M); H10: D from the spreading equals the integral of the
    velocity correlation (Green-Kubo)."""
    # on a ring the order of the balls is kept and the centre of mass is fixed, so every ball stays within one ring
    # length of where it started: the spreading must stop. A ring ten times longer shows what happens before that,
    # and whether the dip of the correlation is a local cage (same time) or an echo around the ring (time grows with it)
    big = "quick" not in sys.argv
    for M, two, lights, rings, events in ((20.0, False, 41, 1000, 40000), (5.0, False, 41, 1000, 40000), (80.0, False, 41, 1000, 40000),
                                          (20.0, False, 401, 150 if big else 20, 120000 if big else 20000),
                                          (20.0, True, 401, 150 if big else 20, 120000 if big else 20000),
                                          (80.0, False, 401, 150 if big else 20, 120000 if big else 20000)):
        t0 = time.time()
        tg, X, V = heavy_in_time(M=M, lights=lights, rings=rings, events=events, two_masses=two)
        dt = tg[1] - tg[0]
        lags = np.unique(np.geomspace(1, len(tg) // 3, 40).astype(int))
        msd = np.array([((X[:, l:] - X[:, :-l]) ** 2).mean() for l in lags])
        V0 = V - V.mean()
        nc = min(len(tg) // 3, 3000)
        C = np.array([(V0[:, l:] * V0[:, :len(tg) - l]).mean() for l in range(nc)])
        dip = int(np.argmin(C[:1000]))
        gk = np.cumsum(C) * dt - 0.5 * C[0] * dt                 # running Green-Kubo integral
        tl = lags * dt
        def slope(lo, hi):
            k = (tl >= lo) & (tl <= hi)
            return np.polyfit(np.log(tl[k]), np.log(msd[k]), 1)[0] if k.sum() >= 2 else float("nan")
        far = tl > tl[-1] / 4
        D_msd = np.polyfit(tl[far], msd[far], 1)[0] / 2
        steps = lambda T: int(round(T / dt))
        gk_msd = lambda T: 2 * np.trapezoid((T - dt * np.arange(steps(T) + 1)) * C[:steps(T) + 1], dx=dt)
        msd_at = lambda T: ((X[:, steps(T):] - X[:, :-steps(T)]) ** 2).mean()
        print(f"M = {M}, {lights} light balls, light masses {'1 and 2' if two else 'equal'}: {len(tg) * dt:.0f} time units per ring, {X.shape[0]} rings ({time.time() - t0:.0f} s)", flush=True)
        print(f"  spreading exponent (2 ballistic, 1 normal, 0.5 single file): t 1-5: {slope(1, 5):.2f}, 5-30: {slope(5, 30):.2f}, "
              f"30-{tl[-1]:.0f}: {slope(30, tl[-1]):.2f}", flush=True)
        print(f"  velocity correlation: first zero at t = {dt * np.argmax(C < 0):.1f}, lowest at t = {dip * dt:.1f} ({C[dip] / C[0]:+.3f})", flush=True)
        print(f"  D from the spreading {D_msd:.4f}; Green-Kubo integral up to t = 5, 20, 50, {nc * dt:.0f}: " +
              ", ".join(f"{gk[min(int(T / dt), nc - 1)]:.4f}" for T in (5, 20, 50, nc * dt)), flush=True)
        Ts = [T for T in (2, 5, 20, 50) if T / dt < nc]
        print(f"  spreading at t = {Ts}: measured " + ", ".join(f"{msd_at(T):.4f}" for T in Ts) +
              "; from the velocity correlation, 2 int (t - s) C(s) ds: " + ", ".join(f"{gk_msd(T):.4f}" for T in Ts), flush=True)


def piston(U, N=400, R=50, seed=51, snapshots=5):
    """H11: a wall starts moving at speed U into a gas at rest (light balls of masses 1 and 2 alternating,
    temperature 1, spacing 1), every collision exact. Returns the front positions (from the start of the
    wall) at evenly spaced times, found where the mean gas velocity falls below U/2."""
    rng = np.random.default_rng(seed)
    m = np.where(np.arange(N) % 2 == 0, 1.0, 2.0)
    L = N + 1.0
    x = np.sort(rng.uniform(0.5, L - 0.5, (R, N)), axis=1)
    v = rng.normal(size=(R, N)) / np.sqrt(m)
    c_s = np.sqrt(3 / m.mean())
    t_end = 0.75 * N / (U + np.sqrt(U * U + c_s * c_s))         # the front stays well inside the gas
    S = t_end * np.arange(1, snapshots + 1) / snapshots
    xs, vs = np.zeros((R, snapshots, N)), np.zeros((R, snapshots, N))
    si = np.zeros(R, int)
    t = np.zeros(R)
    rows = np.arange(R)
    while (si < snapshots).any():
        dt_all = np.full((R, N + 1), np.inf)
        close0 = U - v[:, 0]
        dt_all[:, 0] = np.where(close0 > 0, np.maximum(x[:, 0] - U * t, 0) / np.where(close0 > 0, close0, 1), np.inf)
        close = v[:, :-1] - v[:, 1:]
        dt_all[:, 1:N] = np.where(close > 0, np.maximum(x[:, 1:] - x[:, :-1], 0) / np.where(close > 0, close, 1), np.inf)
        dt_all[:, N] = np.where(v[:, -1] > 0, (L - x[:, -1]) / np.where(v[:, -1] > 0, v[:, -1], 1), np.inf)
        idx = dt_all.argmin(1)
        dt = dt_all[rows, idx]
        while True:                                              # snapshots passed during this step
            hit = (si < snapshots) & (t + dt >= S[np.minimum(si, snapshots - 1)])
            if not hit.any():
                break
            r = np.nonzero(hit)[0]
            ts = S[si[r]]
            xs[r, si[r]] = x[r] + v[r] * (ts - t[r])[:, None]
            vs[r, si[r]] = v[r]
            si[r] += 1
        x += v * dt[:, None]
        t += dt
        a = rows[idx == 0]
        v[a, 0] = 2 * U - v[a, 0]
        b = rows[idx == N]
        v[b, -1] = -v[b, -1]
        p = rows[(idx > 0) & (idx < N)]
        i, j = idx[p] - 1, idx[p]
        m1, m2, u1, u2 = m[i], m[j], v[p, i], v[p, j]
        v[p, i] = ((m1 - m2) * u1 + 2 * m2 * u2) / (m1 + m2)
        v[p, j] = ((m2 - m1) * u2 + 2 * m1 * u1) / (m1 + m2)
    edges = np.arange(0, L + 4, 4.0)
    fronts = []
    for k in range(snapshots):
        pos, vel = xs[:, k].ravel(), vs[:, k].ravel()
        count = np.histogram(pos, edges)[0]
        mean_v = np.histogram(pos, edges, weights=vel)[0] / np.maximum(count, 1)
        smooth = np.convolve(mean_v, np.ones(3) / 3, mode="same")
        above = np.nonzero(smooth > U / 2)[0]
        fronts.append(edges[above.max() + 1] if len(above) else np.nan)
    return S, np.array(fronts), c_s


def shock():
    """H11: the front of a push moves at the speed of sound for a gentle push and faster for a strong one.
    Prediction for a gas with one degree of freedom per ball (gamma = 3), from the jump conditions of an ideal
    gas: front speed U + sqrt(U^2 + c_s^2), with c_s = sqrt(3 T / mean mass)."""
    print("wall speed U   front speed measured   U + sqrt(U^2 + c_s^2)   speed of sound c_s")
    for U in (0.25, 0.5, 1.0, 2.0, 4.0):
        t0 = time.time()
        S, f, c_s = piston(U)
        ok = np.isfinite(f)
        speed = np.polyfit(S[ok], f[ok], 1)[0]
        print(f"{U:5.2f}          {speed:6.3f}                 {U + np.sqrt(U * U + c_s * c_s):6.3f}                  {c_s:.3f}   "
              f"(fronts {', '.join(f'{z:.0f}' for z in f)}; {time.time() - t0:.0f} s)", flush=True)


def piston_stop(U=2.0, t_stop=6.0, N=800, R=50, seed=61, snapshots=12):
    """H12: the wall of `piston` moves at U until the time t_stop and then stands still; the run lasts
    until a front at the pushed speed would be at 0.8 of the gas. The front is where the mean gas velocity, smoothed, still exceeds 0.15."""
    rng = np.random.default_rng(seed)
    m = np.where(np.arange(N) % 2 == 0, 1.0, 2.0)
    L = N + 1.0
    x = np.sort(rng.uniform(0.5, L - 0.5, (R, N)), axis=1)
    v = rng.normal(size=(R, N)) / np.sqrt(m)
    c_s = np.sqrt(3 / m.mean())
    t_end = 0.8 * N / (U + np.sqrt(U * U + c_s * c_s))
    S = t_end * np.arange(1, snapshots + 1) / snapshots
    xs, vs = np.zeros((R, snapshots, N)), np.zeros((R, snapshots, N))
    si = np.zeros(R, int)
    t = np.zeros(R)
    rows = np.arange(R)
    while (si < snapshots).any():
        moving = t < t_stop
        Uw = np.where(moving, U, 0.0)
        xw = U * np.minimum(t, t_stop)
        dt_all = np.full((R, N + 2), np.inf)
        close0 = Uw - v[:, 0]
        dt_all[:, 0] = np.where(close0 > 0, np.maximum(x[:, 0] - xw, 0) / np.where(close0 > 0, close0, 1), np.inf)
        close = v[:, :-1] - v[:, 1:]
        dt_all[:, 1:N] = np.where(close > 0, np.maximum(x[:, 1:] - x[:, :-1], 0) / np.where(close > 0, close, 1), np.inf)
        dt_all[:, N] = np.where(v[:, -1] > 0, (L - x[:, -1]) / np.where(v[:, -1] > 0, v[:, -1], 1), np.inf)
        dt_all[:, N + 1] = np.where(moving, t_stop - t, np.inf)  # the wall stops: an event with no collision
        idx = dt_all.argmin(1)
        dt = dt_all[rows, idx]
        while True:
            hit = (si < snapshots) & (t + dt >= S[np.minimum(si, snapshots - 1)])
            if not hit.any():
                break
            r = np.nonzero(hit)[0]
            ts = S[si[r]]
            xs[r, si[r]] = x[r] + v[r] * (ts - t[r])[:, None]
            vs[r, si[r]] = v[r]
            si[r] += 1
        x += v * dt[:, None]
        t += dt
        a = rows[idx == 0]
        v[a, 0] = 2 * Uw[a] - v[a, 0]
        b = rows[idx == N]
        v[b, -1] = -v[b, -1]
        p = rows[(idx > 0) & (idx < N)]
        i, j = idx[p] - 1, idx[p]
        m1, m2, u1, u2 = m[i], m[j], v[p, i], v[p, j]
        v[p, i] = ((m1 - m2) * u1 + 2 * m2 * u2) / (m1 + m2)
        v[p, j] = ((m2 - m1) * u2 + 2 * m1 * u1) / (m1 + m2)
    edges = np.arange(0, L + 4, 4.0)
    fronts = []
    for k in range(snapshots):
        pos, vel = xs[:, k].ravel(), vs[:, k].ravel()
        count = np.histogram(pos, edges)[0]
        mean_v = np.histogram(pos, edges, weights=vel)[0] / np.maximum(count, 1)
        smooth = np.convolve(mean_v, np.ones(3) / 3, mode="same")
        above = np.nonzero(smooth > 0.15)[0]
        fronts.append(edges[above.max() + 1] if len(above) else np.nan)
    return S, np.array(fronts), c_s, t_stop


def stop():
    """H12: once the push stops, the front slows down toward the speed of sound and not below it."""
    U = 2.0
    S, f, c_s, t_stop = piston_stop(U)
    print(f"wall at U = {U} until t = {t_stop:.0f}, then still; speed of sound {c_s:.3f}; front while pushed {U + np.sqrt(U * U + c_s * c_s):.3f}")
    print("time    front    speed since the last time")
    for k in range(len(S)):
        sp = (f[k] - f[k - 1]) / (S[k] - S[k - 1]) if k else f[0] / S[0]
        print(f"{S[k]:6.1f}  {f[k]:6.0f}   {sp:6.2f}{'   (wall moving)' if S[k] <= t_stop else ''}", flush=True)


def whip_chain(masses, v0=1.0):
    """H13: a row of balls at rest, spacing 1, the first hit to speed v0; every collision computed
    exactly in time order (later collisions included, if any). Returns the final speeds."""
    m = np.asarray(masses, float)
    n = len(m)
    x = np.arange(n, dtype=float)
    v = np.zeros(n)
    v[0] = v0
    events = 0
    while True:
        close = v[:-1] - v[1:]
        dt = np.where(close > 1e-15, (x[1:] - x[:-1]) / np.where(close > 1e-15, close, 1), np.inf)
        i = int(np.argmin(dt))
        if not np.isfinite(dt[i]):
            return v, events
        x += v * dt[i]
        x[i + 1] = max(x[i + 1], x[i])
        m1, m2, u1, u2 = m[i], m[i + 1], v[i], v[i + 1]
        v[i] = ((m1 - m2) * u1 + 2 * m2 * u2) / (m1 + m2)
        v[i + 1] = ((m2 - m1) * u2 + 2 * m1 * u1) / (m1 + m2)
        events += 1


def whip():
    """H13: from a ball of mass 1 to a tip of mass 1/1000 in K equal steps (ratio r = 1000^(-1/K) per link).
    Prediction: tip speed (2/(1+r))^K, which for a gradual taper (many links) tends to sqrt(1000) = 31.6
    (all the energy ends in the tip); one abrupt step gives at most 2."""
    R = 1000.0
    print("links K   ratio r   tip speed (exact run)   (2/(1+r))^K   share of the energy in the tip   collisions")
    for K in (1, 3, 10, 30, 100, 300, 1000):
        r = R ** (-1.0 / K)
        masses = r ** np.arange(K + 1)
        v, ev = whip_chain(masses)
        share = masses[-1] * v[-1] ** 2 / masses[0]
        print(f"{K:5d}     {r:.4f}    {v[-1]:8.3f}                {(2 / (1 + r)) ** K:8.3f}       {share:.4f}                     {ev}", flush=True)
    print(f"limit for a gradual taper: sqrt(1000) = {np.sqrt(R):.3f}")


def string_whip(taper, ratio=1e-3, h=5e-4, width=0.01):
    """H14a: a pulse on a string (tension 1) whose mass per length falls from 1 to `ratio` over the length
    `taper` (exponentially; 0 is a sudden step). Returns the largest sideways speed of the string well past
    the taper, divided by that of the incoming pulse."""
    a, rest = 0.5, 4.0
    L = a + taper + rest
    x = np.arange(0, L, h)
    s = np.clip((x - a) / taper, 0, 1) if taper > 0 else (x >= a).astype(float)
    rho = ratio ** s
    dt = 0.9 * h * np.sqrt(ratio)
    g = lambda z: np.exp(-0.5 * (z / width) ** 2)
    x0 = 0.2
    u_prev = g(x - x0 + dt)                                      # moving right at speed 1 in the first part
    u = g(x - x0)
    v0 = np.max(np.abs(np.gradient(u, h)))                       # incoming sideways speed (speed 1 times slope)
    probe = np.searchsorted(x, a + taper + 0.5)
    best = 0.0
    t_end = (a - x0) + (taper * 2 / np.log(1 / ratio) * (1 - np.sqrt(ratio)) if taper > 0 else 0) + 2.0 * np.sqrt(ratio) + 0.08
    for _ in range(int(t_end / dt)):
        lap = np.zeros_like(u)
        lap[1:-1] = (u[2:] - 2 * u[1:-1] + u[:-2]) / h ** 2
        u_next = 2 * u - u_prev + dt * dt * lap / rho
        u_next[0] = u_next[-1] = 0.0
        best = max(best, abs(u_next[probe] - u_prev[probe]) / (2 * dt))
        u_prev, u = u, u_next
    return best / v0


def light_guide(w_min, taper, h=1 / 30, periods=140, straight=False):
    """H14b: light (a scalar wave, c = 1, wavelength 1) in a guide with metal walls (field zero on them),
    width 3 wavelengths, narrowing linearly over `taper` wavelengths to `w_min` (0: a sudden step), then a
    straight narrow part that ends in a gentle absorber. A source near the left end sends in the lowest mode.
    Returns, in the narrow part, the mean square amplitude on the axis, the power carried along the guide,
    and the width the grid really has there (the walls fall on grid points)."""
    w0 = 3.0
    x_src, x_t, absorb = 4.0, 9.0, 12.0
    L = x_t + taper + 6.0 + absorb
    x = np.arange(0, L, h)
    M = int(round(w0 / 2 / h)) + 1
    y = h * np.arange(-M, M + 1)                                 # symmetric, with the walls of the wide part on grid points
    X, Y = np.meshgrid(x, y, indexing="ij")
    if straight:
        w = np.full_like(x, w0)
    elif taper == 0:
        w = np.where(x < x_t, w0, w_min)
    else:
        w = np.where(x < x_t, w0, np.where(x < x_t + taper, w0 + (w_min - w0) * (x - x_t) / taper, w_min))
    inside = np.abs(Y) < w[:, None] / 2 - h / 4                  # a point on a wall belongs to the wall
    # absorbers that rise slowly (cubic over 3 and 8 wavelengths), so that they reflect little
    sig = np.where(x < 3.0, 2.0 * ((3.0 - x) / 3.0) ** 3, 0.0) + np.where(x > L - absorb, 0.6 * ((x - (L - absorb)) / absorb) ** 3, 0.0)
    dt = 0.5 * h
    damp = np.exp(-sig * dt)[:, None]
    i_s = np.searchsorted(x, x_src)
    mode = np.where(np.abs(y) < w0 / 2 - h / 4, np.cos(np.pi * y / w0), 0.0)
    u = np.zeros_like(X)
    u_prev = np.zeros_like(X)
    omega = 2 * np.pi
    steps = int(periods / dt)
    start = x_t if straight else x_t + taper
    probe = (x > start + 0.5) & (x < start + 4.5)
    j0 = np.argmin(np.abs(y))
    wide = (x > x_src + 1.0) & (x < x_t - 0.5)                   # between the source and the narrowing
    acc, acc_w, count = np.zeros((probe.sum(), len(y)), complex), np.zeros(wide.sum(), complex), 0
    for n in range(steps):
        lap = np.zeros_like(u)
        lap[1:-1, 1:-1] = (u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2] - 4 * u[1:-1, 1:-1]) / h ** 2
        u_next = (2 * u - u_prev + dt * dt * lap) * damp
        t = n * dt
        ramp = np.sin(0.5 * np.pi * min(t / 20.0, 1.0)) ** 2           # a smooth start: little light near the cutoff frequency
        u_next[i_s] += dt * dt * 50.0 * mode * np.sin(omega * t) * ramp / h
        u_next[~inside] = 0.0
        u_prev, u = u, u_next
        if t > periods - 30:                                     # the part at the source's frequency only (lock-in):
            acc += u[probe] * np.exp(-1j * omega * t)            # slow ringing near the cutoff frequency is left out
            acc_w += u[wide, j0] * np.exp(-1j * omega * t)
            count += 1
    U = 2 * acc / count
    Ux = np.gradient(U, h, axis=0)
    flux = -0.5 * np.real(1j * omega * U * np.conj(Ux)).sum(1) * h  # time-averaged power through each cross-section
    w_grid = h * (inside[probe].sum(1).mean() + 1)
    # each part holds a wave going on (e^{-ikx} in this lock-in) and a weaker one coming back (e^{+ikx})
    def split(xs, axis, width):
        if width <= 0.5:                                         # no wave goes on below half a wavelength
            return float("nan"), 0.0
        kx = np.sqrt(omega ** 2 - (np.pi / width) ** 2)
        basis = np.vstack([np.exp(-1j * kx * xs), np.exp(1j * kx * xs)]).T
        (a, b), *_ = np.linalg.lstsq(basis, axis, rcond=None)
        return abs(a) ** 2, abs(b / a) ** 2
    fwd, back = split(x[probe], U[:, j0], w_grid)
    _, R_wide = split(x[wide], 2 * acc_w / count, w0)
    P_forward = np.mean(flux) / (1 - back)                       # net power = forward - backward
    return float(fwd), float(P_forward), float(w_grid), float(R_wide), float(back)


def light_whip():
    """H14: the whip for waves. (a) A string: with a gradual taper the energy flux is kept and the sideways
    speed grows only as (mass per length)^(-1/4), 1000^(1/4) = 5.62, because the pulse stretches as the wave
    speeds up; a sudden step gives at most 2Z1/(Z1+Z2) = 1.94 (the balls of H13 gave 31.6 and 2).
    (b) Light in a narrowing metal guide: the energy flux A^2 w v_g / 2 is kept, so the field grows as the
    guide narrows and the light slows (v_g = sqrt(1 - (1/2w)^2)), until the width reaches half a wavelength:
    below that no light passes. A sudden narrowing reflects much of it."""
    print("(a) string, mass per length 1 -> 1/1000")
    print("taper length   tip speed / incoming   gradual limit 5.62, sudden step 1.94")
    for taper in (0.0, 0.05, 0.2, 1.0, 3.0):
        print(f"{taper:6.2f}         {string_whip(taper):.3f}", flush=True)
    print("\n(b) light, guide 3 wavelengths wide narrowing to w; field squared on the axis and power, relative to a guide that stays wide")
    a0, p0, w0g, _, _ = light_guide(3.0, 0.0, straight=True)
    k = lambda w: np.sqrt(1 - (1 / (2 * w)) ** 2) if w > 0.5 else 0.0   # k/omega = v_g/c of the lowest mode
    print("w (grid)   taper   reflected at the narrowing   (from the absorber)   field^2 per power, wave going on: measured   predicted 3 v_g(3) / (w v_g(w))")
    for w_min, taper in ((1.5, 10.0), (1.0, 10.0), (0.7, 10.0), (0.6, 10.0), (0.6, 0.0), (0.45, 10.0)):
        if w_min <= 0.5:                                         # no mode passes: only the reflection is meaningful
            _, p1, wg, R, _ = light_guide(w_min, taper)
            print(f"{w_min:4.2f} ({wg:.3f})  {taper:4.0f}    {R:8.3f}                                  no light passes (power beyond the narrowing {p1 / p0:.1e} of the incoming)", flush=True)
            continue
        a1, p1, wg, R, back = light_guide(w_min, taper)
        per_power = (a1 / p1) / (a0 / p0)
        pred = w0g * k(w0g) / (wg * k(wg))
        print(f"{w_min:4.2f} ({wg:.3f})  {taper:4.0f}    {R:8.3f}                     ({back:.3f})            {per_power:8.3f}                     {pred:8.3f}", flush=True)


def squeeze_light(beta, shrink=10.0):
    """H15: light (c = 1) between a fixed mirror at 0 and a mirror coming in at speed beta from 1, bounce
    by bounce; each bounce off the moving mirror multiplies the frequency by (1 + beta)/(1 - beta) (the
    Doppler shift there and back). Runs until the gap is 1/shrink. Returns the final frequency times the
    final gap (1 if frequency x length is kept), and the number of bounces."""
    t, x, omega, right, bounces = 0.0, 0.0, 1.0, True, 0
    while True:
        if right:                                                # meet the mirror at 1 - beta t
            t_hit = (1 - x + t) / (1 + beta)                     # x + (t' - t) = 1 - beta t'
            gap = 1 - beta * t_hit
            if gap < 1 / shrink:
                return omega * (1 - beta * t), bounces
            t, x, omega, right = t_hit, gap, omega * (1 + beta) / (1 - beta), False
        else:
            t, x, right = t + x, 0.0, True
        bounces += 1


def squeeze_ball(U, shrink=10.0):
    """The same for a ball of speed 1 between a fixed wall at 0 and a wall coming in at speed U: each
    bounce off the moving wall adds 2U to its speed. Returns final speed times final gap."""
    t, x, v, right, bounces = 0.0, 0.0, 1.0, True, 0
    while True:
        if right:
            t_hit = (1 - x + v * t) / (v + U)
            gap = 1 - U * t_hit
            if gap < 1 / shrink:
                return v * (1 - U * t), bounces
            t, x, v, right = t_hit, gap, v + 2 * U, False
        else:
            t, x, right = t + x / v, 0.0, True
        bounces += 1


def squeeze():
    """H15: squeezing a wave or a gas. Prediction: a slow squeeze keeps frequency x length for light and
    speed x length for a ball (the same adiabatic invariant), so squeezing tenfold gives ten times the
    frequency, or the speed (a hundred times the temperature); a fast squeeze gives more."""
    print("wall speed (of the light's / ball's speed)   light: frequency x gap   bounces   ball: speed x gap   bounces   (start: 1; squeezed 10 times)")
    for b in (1e-4, 1e-3, 1e-2, 0.1, 0.3, 0.6):
        wl, nl = squeeze_light(b)
        wb, nb = squeeze_ball(b)
        print(f"{b:8.4f}                                      {wl:8.4f}               {nl:7d}     {wb:8.4f}            {nb:7d}", flush=True)


def pendulum(t_pull, phase, L0=1.0, L1=0.25, theta0=0.05, g=1.0):
    """H16: a pendulum whose string is pulled in from L0 to L1 at a steady rate over the time t_pull,
    starting at a given phase of its swing. Equation of motion (no mass): d/dt(L^2 theta') = -g L sin(theta).
    Returns the swing's energy over its frequency, after over before, and the amplitude after over before."""
    w0 = np.sqrt(g / L0)
    th, om = theta0 * np.cos(phase), -theta0 * w0 * np.sin(phase)
    rate = (L1 - L0) / t_pull
    L = lambda t: L0 + rate * min(t, t_pull)
    Ld = lambda t: rate if t < t_pull else 0.0
    rhs = lambda t, y: [y[1], -(g / L(t)) * np.sin(y[0]) - 2 * Ld(t) / L(t) * y[1]]
    sol = solve_ivp(rhs, (0, t_pull), [th, om], method="DOP853", rtol=1e-10, atol=1e-13, max_step=min(0.05, t_pull / 20))
    th1, om1 = sol.y[:, -1]
    energy = lambda Lx, a, b: 0.5 * Lx ** 2 * b * b + g * Lx * (1 - np.cos(a))   # the swing's energy
    J0 = energy(L0, th, om) / w0
    J1 = energy(L1, th1, om1) / np.sqrt(g / L1)
    amp1 = np.sqrt(th1 ** 2 + (om1 / np.sqrt(g / L1)) ** 2)      # small swings: the amplitude from angle and speed
    return J1 / J0, amp1 / theta0


def shorten():
    """H16: slowly the swing's energy over its frequency is kept (Einstein's answer to Lorentz in 1911, the
    root of E = n h nu), and the amplitude grows as (L0/L1)^(3/4) = 2.83; a fast pull breaks it, by an amount
    that depends on where in the swing the pull comes (unlike H15, which was exact at any speed)."""
    period = 2 * np.pi
    print("time of the pull (periods of the long pendulum)   E/omega after/before: mean, smallest, largest over 12 phases   amplitude after/before (mean)   predicted slowly: 1 and 2.83")
    for k in (0.01, 0.1, 0.5, 2.0, 10.0, 50.0):
        res = np.array([pendulum(k * period, ph) for ph in np.linspace(0, 2 * np.pi, 12, endpoint=False)])
        print(f"{k:8.2f}                                          {res[:, 0].mean():7.4f}  {res[:, 0].min():7.4f}  {res[:, 0].max():7.4f}"
              f"                              {res[:, 1].mean():6.3f}", flush=True)


def charge_change(ramp, Z0=1.0, Z1=2.0, h=0.05, R=300.0, dt=0.005):
    """H17: an electron in the lowest s state around a nucleus of charge Z0; the charge is raised to Z1
    linearly over the time `ramp` (0: at once, as in the beta decay of tritium to helium-3). The radial
    Schrodinger equation is stepped with Crank-Nicolson; afterwards the state is split over the states of
    the new atom. Returns P(lowest state), P(other bound states), P(free: the electron has left)."""
    from scipy.linalg import solve_banded, eigh_tridiagonal
    r = h * np.arange(1, int(R / h))
    n = len(r)
    off = np.full(n - 1, -0.5 / h ** 2)

    def ground(Z):
        e, v = eigh_tridiagonal(1 / h ** 2 - Z / r, off, select="i", select_range=(0, 0))
        return v[:, 0]
    psi = ground(Z0).astype(complex)
    t = 0.0
    while t < ramp - 1e-12:
        step = min(dt, ramp - t)
        Z = Z0 + (Z1 - Z0) * (t + step / 2) / ramp
        d = 1 / h ** 2 - Z / r
        ab = np.zeros((3, n), complex)
        ab[0, 1:] = 0.5j * step * off
        ab[1] = 1 + 0.5j * step * d
        ab[2, :-1] = 0.5j * step * off
        rhs = (1 - 0.5j * step * d) * psi
        rhs[:-1] -= 0.5j * step * off * psi[1:]
        rhs[1:] -= 0.5j * step * off * psi[:-1]
        psi = solve_banded((1, 1), ab, rhs)
        t += step
    e, v = eigh_tridiagonal(1 / h ** 2 - Z1 / r, off)
    p = np.abs(v.T @ psi) ** 2
    return float(p[0]), float(p[1:][e[1:] < 0].sum()), float(p[e > 0].sum())


def jumps():
    """H17: a sudden change leaves the electron in the new atom's states with the weights of the overlaps:
    the lowest state with (8 (Z0 Z1)^(3/2) / (Z0 + Z1)^3)^2 = 512/729 = 0.7023 for 1 -> 2, the rest
    shared between higher bound states (a jump up) and freedom (the electron is shaken off). A slow change
    keeps the electron in the lowest state (H16 for an atom)."""
    print("time of the change (atomic units; 1s-2s period of He+ 4.2)   stays lowest   jumps to another bound state   shaken off")
    for ramp in (0.0, 0.1, 0.5, 1.0, 3.0, 10.0, 30.0):
        a, b, c = charge_change(ramp)
        print(f"{ramp:6.1f}                                                       {a:.4f}         {b:.4f}                        {c:.4f}", flush=True)
    print(f"overlap formula for a sudden change: {(8 * 2 ** 1.5 / 27) ** 2:.4f}")


def _radial(Z, h=0.05, R=300.0, count=1):
    from scipy.linalg import eigh_tridiagonal
    r = h * np.arange(1, int(R / h))
    e, v = eigh_tridiagonal(1 / h ** 2 - Z / r, np.full(len(r) - 1, -0.5 / h ** 2), select="i", select_range=(0, count - 1))
    return r, e, v


def timing():
    """H18: an electron in (1s + 2s)/sqrt 2 around charge 1 swells and shrinks with the period 2 pi / (E2 - E1);
    the charge jumps to 2 after a wait. Prediction: the share left in the new lowest state swings with that
    period; from pure 1s it is the same whenever the jump comes (0.7023)."""
    r, e, v = _radial(1.0, count=2)
    _, _, g = _radial(2.0)
    a, b = g[:, 0] @ v[:, 0], g[:, 0] @ v[:, 1]
    period = 2 * np.pi / (e[1] - e[0])
    print(f"1s-2s period around charge 1: {period:.2f}; share left in the new lowest state after a wait t:")
    print("wait / period      from (1s+2s)/sqrt2     from pure 1s     formula |a + b e^(-i dE t)|^2 / 2")
    for frac in np.linspace(0, 1, 9):
        t = frac * period
        psi = (v[:, 0] * np.exp(-1j * e[0] * t) + v[:, 1] * np.exp(-1j * e[1] * t)) / np.sqrt(2)
        p_mix = abs(g[:, 0] @ psi) ** 2
        p_pure = abs(g[:, 0] @ (v[:, 0] * np.exp(-1j * e[0] * t))) ** 2
        print(f"{frac:6.3f}             {p_mix:.4f}                 {p_pure:.4f}           {abs(a + b * np.exp(-1j * (e[1] - e[0]) * t)) ** 2 / 2:.4f}", flush=True)


def kick():
    """H19: the nucleus gets a sudden kick (as in a recoil); in the electron's frame every point gets the
    momentum q, and it stays in its state with |<psi| e^{i q.r} |psi>|^2. For 1s that cannot depend on the
    direction; for 2p_z it does: the density is f(r) cos^2 theta = f (1/3 + (2/3) P2(cos theta)), so the
    overlap is 4 pi int f r^2 [j0(qr)/3 - (2/3) j2(qr) P2(cos alpha)] dr for a kick at angle alpha to the axis.
    For small q: 1 - q^2 <(q.r)^2> = 1 - 18 q^2 along the axis, 1 - 6 q^2 across."""
    from scipy.integrate import quad
    from scipy.special import spherical_jn
    f2p = lambda r: (r * np.exp(-r / 2)) ** 2 / (32 * np.pi)          # |psi_2p_z|^2 = f(r) cos^2 theta
    f1s = lambda r: np.exp(-2 * r) / np.pi
    norm2p = 4 * np.pi * quad(lambda r: f2p(r) * r * r / 3, 0, np.inf)[0]
    print(f"(norm of 2p: {norm2p:.6f})")
    print("kick q (a.u.)   1s (any direction)   2p_z, kick along the axis   2p_z, kick across   small-q rule along / across")
    for q in (0.05, 0.1, 0.2, 0.3, 0.5):
        j0 = lambda r: spherical_jn(0, q * r)
        j2 = lambda r: spherical_jn(2, q * r)
        s1 = abs(4 * np.pi * quad(lambda r: f1s(r) * r * r * j0(r), 0, np.inf, limit=200)[0]) ** 2
        F = lambda P2: abs(4 * np.pi * quad(lambda r: f2p(r) * r * r * (j0(r) / 3 - (2 / 3) * j2(r) * P2), 0, np.inf, limit=200)[0]) ** 2
        print(f"{q:5.2f}           {s1:.4f}               {F(1.0):.4f}                      {F(-0.5):.4f}              "
              f"{max(1 - 18 * q * q, 0):.4f} / {max(1 - 6 * q * q, 0):.4f}", flush=True)


def spin_turn():
    """H20: a spin along a field of strength omega (Larmor frequency) while the field turns by theta over the
    time T. Prediction: turned fast, the spin is left behind and is flipped with probability sin^2(theta/2);
    turned slowly, it follows and is not flipped."""
    from scipy.integrate import solve_ivp
    theta, omega = 2 * np.pi / 3, 1.0
    print(f"field turned by {np.degrees(theta):.0f} degrees; sin^2(theta/2) = {np.sin(theta / 2) ** 2:.4f}")
    print("time of the turn (Larmor periods)   probability of a flip")
    for k in (0.001, 0.01, 0.1, 0.5, 1, 3, 10, 30):
        T = k * 2 * np.pi / omega
        B = lambda t: np.array([np.sin(theta * min(t / T, 1)), 0.0, np.cos(theta * min(t / T, 1))])
        sol = solve_ivp(lambda t, S: omega * np.cross(B(t), S), (0, T), [0.0, 0.0, 1.0], rtol=1e-10, atol=1e-12, max_step=T / 200)
        S = sol.y[:, -1]
        print(f"{k:8.3f}                            {(1 - S @ B(T)) / 2:.4f}", flush=True)


def zeno():
    """H21: a two-level system driven out of its state at the Rabi frequency Omega for the time T (pi / Omega:
    left alone it ends fully in the other state), checked N times on the way. Prediction: it is still in its
    state with probability cos(Omega T / 2N)^(2N), which tends to 1 (Lean: zeno_limit)."""
    from scipy.linalg import expm
    Omega, T = 1.0, np.pi
    H = 0.5 * Omega * np.array([[0, 1], [1, 0]], complex)
    print("checks N   still in the first state (stepped)   cos(Omega T / 2N)^(2N)")
    for N in (1, 2, 5, 10, 30, 100, 1000):
        U = expm(-1j * H * T / N)
        psi, keep = np.array([1, 0], complex), 1.0
        for _ in range(N):
            psi = U @ psi
            p = abs(psi[0]) ** 2
            keep *= p
            psi = np.array([1, 0], complex)                     # the check found it in the first state
        print(f"{N:6d}     {keep:.4f}                                {np.cos(Omega * T / (2 * N)) ** (2 * N):.4f}", flush=True)


def echo():
    """H22: 2000 spins with spread-out precession frequencies (spread sigma = 1) lose step; a flip (a turn by
    180 degrees about x) at tau brings them back together at 2 tau, however wide the spread. Spins whose
    frequencies also wander at random lose part of the echo."""
    rng = np.random.default_rng(71)
    n, tau, dt = 2000, 5.0, 0.01
    for wander in (0.0, 0.05, 0.3):
        delta = rng.normal(size=n)
        S = np.tile([1.0, 0.0, 0.0], (n, 1))                    # all along x after a first pulse
        rows = []
        for step in range(int(2.5 * tau / dt) + 1):
            t = step * dt
            if abs(t - tau) < dt / 2:
                S[:, 1] *= -1; S[:, 2] *= -1                     # 180 degrees about x
            if any(abs(t - c) < dt / 2 for c in (0.0, 0.5 * tau, tau - dt, 1.5 * tau, 2 * tau, 2.5 * tau)):
                rows.append((t, np.hypot(S[:, 0].mean(), S[:, 1].mean())))
            c, s = np.cos(delta * dt), np.sin(delta * dt)        # precession about z
            S[:, 0], S[:, 1] = c * S[:, 0] - s * S[:, 1], s * S[:, 0] + c * S[:, 1]
            delta += wander * np.sqrt(dt) * rng.normal(size=n)
        print(f"frequencies wandering {wander}: coherence at t = " + ", ".join(f"{t:.1f}: {m:.3f}" for t, m in rows) +
              f"   (no flip: exp(-t^2/2) at 2 tau = {np.exp(-(2 * tau) ** 2 / 2):.1e})", flush=True)


def zeno_atom():
    """H23: the charge of H17 raised from 1 to 2 over the time 3 (left alone, 0.87 end in the lowest state),
    now checked N times on the way for being in the lowest state of the charge at that moment. Prediction:
    the more checks, the more stay: the checks drag the electron along."""
    from scipy.linalg import solve_banded
    h, R, dt, ramp = 0.05, 300.0, 0.005, 3.0
    r, _, v0 = _radial(1.0)
    n = len(r)
    off = np.full(n - 1, -0.5 / h ** 2)
    steps = int(round(ramp / dt))
    print("checks N   kept by the checks   then in the new lowest state   together")
    for N in (0, 1, 3, 10, 30, 100):
        psi = v0[:, 0].astype(complex)
        check_at = set(int(round(k * steps / (N + 1))) for k in range(1, N + 1)) if N else set()
        kept = 1.0
        for s_ in range(steps):
            Z = 1.0 + (s_ + 0.5) / steps
            d = 1 / h ** 2 - Z / r
            ab = np.zeros((3, n), complex)
            ab[0, 1:] = 0.5j * dt * off
            ab[1] = 1 + 0.5j * dt * d
            ab[2, :-1] = 0.5j * dt * off
            rhs = (1 - 0.5j * dt * d) * psi
            rhs[:-1] -= 0.5j * dt * off * psi[1:]
            rhs[1:] -= 0.5j * dt * off * psi[:-1]
            psi = solve_banded((1, 1), ab, rhs)
            if s_ + 1 in check_at:
                g = _radial(1.0 + (s_ + 1) / steps)[2][:, 0]
                amp = g @ psi
                kept *= abs(amp) ** 2
                psi = g.astype(complex) * amp / abs(amp)          # found in the lowest state
        g2 = _radial(2.0)[2][:, 0]
        final = abs(g2 @ psi) ** 2
        print(f"{N:6d}     {kept:.4f}               {final:.4f}                         {kept * final:.4f}", flush=True)


def landau_zener():
    """H24: two levels whose energies cross at the rate v (H = (v t / 2) sigma_z + g sigma_x), started in
    one of them long before the crossing. Prediction: it is still in the same (crossing) level long after
    with probability exp(-2 pi g^2 / v): fast passage jumps across the gap, slow passage follows it."""
    from scipy.integrate import solve_ivp
    g = 0.5
    print("crossing rate v   jumped across (stayed in the crossing level)   exp(-2 pi g^2 / v)")
    for v in (0.2, 0.5, 1.0, 2.0, 5.0, 10.0, 30.0):
        T = max(60.0 / v, 60.0 * g / v) * 4
        def rhs(t, y):
            psi = y[:2] + 1j * y[2:]
            d = -1j * np.array([v * t / 2 * psi[0] + g * psi[1], g * psi[0] - v * t / 2 * psi[1]])
            return np.concatenate([d.real, d.imag])
        sol = solve_ivp(rhs, (-T, T), [1, 0, 0, 0], rtol=1e-9, atol=1e-11, max_step=0.05)
        p = sol.y[0, -1] ** 2 + sol.y[2, -1] ** 2
        print(f"{v:6.1f}            {p:.4f}                                         {np.exp(-2 * np.pi * g * g / v):.4f}", flush=True)


def anti_zeno():
    """H25: one level coupled to a band of 400 close levels (band 1 to 3, coupling 0.02 to each), checked
    every tau. The decay rate with checks is -ln(survival over tau) / tau. Prediction: for a band away from
    the level, rare checks hardly let it decay, checks at tau ~ 1 / (distance to the band) make it decay
    fastest (anti-Zeno) and very frequent checks stop it (Zeno); for a band around the level only the
    Zeno side appears, the rate rising to the golden-rule value 2 pi c^2 rho."""
    M, c = 400, 0.02
    for label, lo, hi in (("band 1 to 3 (away from the level)", 1.0, 3.0), ("band -1 to 1 (around the level)", -1.0, 1.0)):
        e = np.linspace(lo, hi, M)
        H = np.diag(np.concatenate([[0.0], e]))
        H[0, 1:] = H[1:, 0] = c
        w, V = np.linalg.eigh(H)
        golden = 2 * np.pi * c * c * M / (hi - lo)
        rates = []
        for tau in (0.03, 0.1, 0.3, 1.0, 3.0, 10.0, 30.0):
            amp = np.sum(V[0] ** 2 * np.exp(-1j * w * tau))
            rates.append((tau, -np.log(abs(amp) ** 2) / tau))
        print(f"{label}: golden-rule rate if resonant {golden:.4f}; rate with checks every tau: " +
              ", ".join(f"{t:g}: {r:.4f}" for t, r in rates), flush=True)


def rydberg(n0=30, sigma=1.2):
    """H26: a wave packet of s states around n0 = 30 (weights exp(-(n-n0)^2 / 2 sigma^2), sigma = 1.2).
    Prediction from the level spacing: it comes back to its start every Kepler period 2 pi n0^3 (the
    Bohr orbit), spreads within a few orbits, splits into two at a quarter of the revival time
    T_rev = 4 pi n0^4 / 3 (return every half orbit), is whole again but half an orbit late at T_rev/2,
    and fully back at T_rev. Measured by the return probability |<psi(0)|psi(t)>|^2 with the grid's levels.
    (At n0 = 15 the third-order part of the levels, 2 k^3 / n^5, smears the fractional revivals.)"""
    from scipy.linalg import eigh_tridiagonal
    h, R = 0.25, 3.5 * (n0 + 6) ** 2
    r = h * np.arange(1, int(R / h))
    lo, hi = n0 - 6, n0 + 6
    e, v = eigh_tridiagonal(1 / h ** 2 - 1 / r, np.full(len(r) - 1, -0.5 / h ** 2), select="i", select_range=(lo - 1, hi - 1))
    n = np.arange(lo, hi + 1)
    w = np.exp(-0.5 * ((n - n0) / sigma) ** 2)
    w /= w.sum()
    print(f"energies n = {n0 - 1}, {n0}, {n0 + 1} from the grid: " + ", ".join(f"{x:.8f}" for x in e[5:8]) + "  (-1/2n^2: " +
          ", ".join(f"{-0.5 / k ** 2:.8f}" for k in (n0 - 1, n0, n0 + 1)) + ")")
    T_cl, T_rev = 2 * np.pi * n0 ** 3, 4 * np.pi * n0 ** 4 / 3
    A = lambda ts: np.abs(np.exp(-1j * np.outer(ts, e)) @ w) ** 2
    print("window (two Kepler periods from t)   highest return   returns at (in Kepler periods after t)")
    for label, t0 in (("1 orbit", T_cl * 0.5), ("4 orbits", 3.5 * T_cl), ("T_rev/4", T_rev / 4 - T_cl), ("T_rev/2", T_rev / 2 - T_cl),
                      ("T_rev", T_rev - T_cl)):
        ts = t0 + np.linspace(0, 2 * T_cl, 8001)
        a = A(ts)
        peaks = [k for k in range(1, len(a) - 1) if a[k] > a[k - 1] and a[k] >= a[k + 1] and a[k] > 0.3 * a.max()]
        print(f"{label:8s} ({t0:7.0f})               {a.max():.3f}            " + ", ".join(f"{(ts[k] - t0) / T_cl:.2f}" for k in peaks), flush=True)


def echo_diffusion():
    """H27: walkers diffusing (D = 0.5) in a field that grows along x (phase rate k x); a flip at tau.
    Prediction: the echo at 2 tau is exp(-(2/3) D k^2 tau^3), falling with the cube of the time; the slope
    of -ln(echo) against tau^3 gives D back."""
    rng = np.random.default_rng(81)
    D, k, n, dt = 0.5, 0.2, 20000, 0.01
    rows = []
    for tau in (1.0, 2.0, 3.0, 4.0, 5.0):
        steps = int(round(tau / dt))
        x = np.zeros(n)
        phase = np.zeros(n)
        for s_ in range(2 * steps):
            sign = 1.0 if s_ < steps else -1.0
            x_new = x + np.sqrt(2 * D * dt) * rng.normal(size=n)
            phase += sign * k * 0.5 * (x + x_new) * dt
            x = x_new
        echo = abs(np.mean(np.exp(1j * phase)))
        rows.append((tau, echo))
        print(f"tau {tau:.0f}: echo {echo:.4f}   exp(-(2/3) D k^2 tau^3) = {np.exp(-(2 / 3) * D * k * k * tau ** 3):.4f}", flush=True)
    t3 = np.array([r[0] ** 3 for r in rows])
    y = -np.log([r[1] for r in rows])
    slope = np.sum(t3 * y) / np.sum(t3 * t3)
    print(f"D from the slope of -ln(echo) against tau^3: {slope / ((2 / 3) * k * k):.4f} (set: {D})")


def zeno_tunnel(steps=4000, Ns=(0, 1, 3, 10, 30, 100, 300), soft=0.0):
    """H28: a particle in a double well, V = (x^2 - b^2)^2, starts in the left well and tunnels to the right
    in half a tunnelling period. Checked N times on the way for being on the left (x < 0), it should stay."""
    from scipy.linalg import solve_banded, eigh_tridiagonal
    b, h = 1.5, 0.01
    x = np.arange(-4, 4 + h / 2, h)
    V = (x * x - b * b) ** 2
    off = np.full(len(x) - 1, -0.5 / h ** 2)
    e, v = eigh_tridiagonal(1 / h ** 2 + V, off, select="i", select_range=(0, 1))
    half = np.pi / (e[1] - e[0])
    left0 = (v[:, 0] + v[:, 1]) / np.sqrt(2)
    if np.sum(left0[x < 0] ** 2) < 0.5:
        left0 = (v[:, 0] - v[:, 1]) / np.sqrt(2)
    print(f"lowest two levels {e[0]:.5f}, {e[1]:.5f}; half a tunnelling period {half:.1f}")
    dt = half / steps
    d = 1 / h ** 2 + V
    ab = np.zeros((3, len(x)), complex)
    ab[0, 1:] = 0.5j * dt * off
    ab[1] = 1 + 0.5j * dt * d
    ab[2, :-1] = 0.5j * dt * off
    print("checks N   kept by the checks   on the left at the end   together")
    mask = (x < 0).astype(float) if soft <= 0 else 0.5 * (1 - np.tanh(x / soft))   # a sharp or a smooth "left?"
    for N in Ns:
        psi = left0.astype(complex)
        kept = 1.0
        checks = set(int(round(j * steps / (N + 1))) for j in range(1, N + 1))
        for s_ in range(steps):
            rhs = (1 - 0.5j * dt * d) * psi
            rhs[:-1] -= 0.5j * dt * off * psi[1:]
            rhs[1:] -= 0.5j * dt * off * psi[:-1]
            psi = solve_banded((1, 1), ab, rhs)
            if s_ + 1 in checks and soft < 0:                              # "is it in the left-well state?"
                amp = left0 @ psi
                kept *= abs(amp) ** 2
                psi = left0.astype(complex) * amp / abs(amp)
            elif s_ + 1 in checks:
                psi = psi * np.sqrt(mask)
                p = np.sum(np.abs(psi) ** 2)
                kept *= p
                psi /= np.sqrt(p)
        left = np.sum(np.abs(psi[x < 0]) ** 2)
        print(f"{N:6d}     {kept:.4f}               {left:.4f}                   {kept * left:.4f}", flush=True)


def fermi_ulam():
    """H29: a ball between a fixed wall and a shaking one (the simplified Fermi-Ulam map: each hit adds
    U sin(phase) to the speed, the phase moves on by K / speed until the next hit). Prediction: with the
    wall shaking regularly the speed stays bounded; with the phase at random at each hit the mean square
    speed grows by U^2/2 per hit, without limit."""
    rng = np.random.default_rng(91)
    U, K, n = 1.0, 100.0, 5000
    v = np.full(n, 2.0) + 0.1 * rng.random(n)
    vr = v.copy()
    ph = 2 * np.pi * rng.random(n)
    print("hits      regular wall: mean v^2   largest v      random phases: mean v^2   4 + hits U^2/2")
    for hit in range(1, 100001):
        v = np.abs(v + U * np.sin(ph))
        ph = (ph + K / np.maximum(v, 1e-9)) % (2 * np.pi)
        vr = np.abs(vr + U * np.sin(2 * np.pi * rng.random(n)))
        if hit in (10, 100, 1000, 10000, 100000):
            print(f"{hit:6d}    {np.mean(v * v):10.2f}              {v.max():8.2f}       {np.mean(vr * vr):10.2f}               {4 + hit * U * U / 2:.1f}", flush=True)


def light_in_matter(omega, w0=2.0, wp=1.0, gamma=0.02, dx=0.02, L=70.0, fit=(14, 30)):
    """Light (E, H on a 1D grid, c = 1) enters a medium at x = 10 made of electrons on springs: each is
    pushed sideways by E and pulled back with the spring frequency w0; the sheet of electrons carries the
    current J = dP/dt, P'' = -w0^2 P - gamma P' + wp^2 E. No index is put in. The wave number inside is
    read from the phase of the steady field. Returns (n = k / omega, absorption per unit length, phase of
    the electrons' swing behind the field in degrees)."""
    dt = 0.5 * dx
    x = dx * np.arange(int(L / dx))
    med = (x >= 10.0).astype(float)
    sig = np.where(x > L - 15, 3.0 * ((x - (L - 15)) / 15) ** 3, 0.0)          # absorber at the far end
    sig[x < 3] = 3.0 * ((3 - x[x < 3]) / 3) ** 3
    E = np.zeros_like(x); H = np.zeros(len(x) - 1); P = np.zeros_like(x); J = np.zeros_like(x)
    period = 2 * np.pi / omega
    T = 150.0 + 40 * period
    steps = int(T / dt)
    lock_from = steps - int(20 * period / dt)
    aE = np.zeros_like(x, complex); aP = np.zeros_like(x, complex)
    src = int(6.0 / dx)
    for s in range(steps):
        t = s * dt
        H -= dt / dx * (E[1:] - E[:-1]) + dt * 0.5 * (sig[1:] + sig[:-1]) * H
        J += dt * med * (-w0 * w0 * P - gamma * J + wp * wp * E)
        P += dt * J
        E[1:-1] -= dt / dx * (H[1:] - H[:-1]) + dt * J[1:-1] + dt * sig[1:-1] * E[1:-1]
        E[src] += dt * np.sin(omega * t) * min(t / (10 * period), 1.0)
        if s >= lock_from:
            ph = np.exp(-1j * omega * t)
            aE += E * ph; aP += P * ph
    sel = (x > fit[0]) & (x < fit[1])
    phase = np.unwrap(np.angle(aE[sel]))
    amp = np.log(np.abs(aE[sel]))
    k = -np.polyfit(x[sel], phase, 1)[0]
    alpha = -np.polyfit(x[sel], amp, 1)[0]
    lag = np.degrees(np.angle(aE[sel] / aP[sel]).mean())
    return k / omega, alpha, lag


def refraction():
    """H30: the index of refraction comes from electrons shaken sideways by the light. Electrons on springs
    (frequency w0 = 2, strength wp = 1), driven by the field, re-radiate; their wave adds to the light with
    a shifted phase. Prediction, from the swing of one driven electron: n^2 = 1 + wp^2 / (w0^2 - w^2):
    above 1 below the spring frequency (the electrons swing with the field), below 1 above it (against
    it), no wave between w0 and sqrt(w0^2 + wp^2). H31: if the springs are stiffer one way (w0 = 2 for one
    polarisation, 2.5 for the other) the two polarisations get different indices (birefringence); with equal
    springs the same."""
    print("omega   n measured   n from one driven electron   electrons lag the field by   absorption per length")
    for w in (0.5, 1.0, 1.5, 1.8, 2.1, 2.6, 3.0, 4.0):
        n, a, lag = light_in_matter(w)
        n2 = 1 + 1.0 / (4.0 - w * w)
        pred = f"{np.sqrt(n2):.4f}" if n2 > 0 else "none (n^2 < 0)"
        print(f"{w:4.1f}    {n:.4f}       {pred:15s}              {lag:6.1f} deg                  {a:.4f}", flush=True)
    n, a, _ = light_in_matter(2.1, fit=(10.2, 12.0))
    print(f"2.1 just inside the surface: field dies away by {a:.3f} per unit length; predicted "
          f"omega sqrt(-n^2) = {2.1 * np.sqrt(1 / (4.41 - 4) - 1):.3f} (the light is turned back)")
    print("H31: the same light with the springs stiffer for one polarisation")
    print("omega   n (springs 2.0)   n (springs 2.5)   predicted          difference")
    for w in (0.5, 1.0, 1.5):
        a_, b_ = light_in_matter(w, 2.0)[0], light_in_matter(w, 2.5)[0]
        print(f"{w:4.1f}    {a_:.4f}            {b_:.4f}            {np.sqrt(1 + 1 / (4 - w * w)):.4f} / {np.sqrt(1 + 1 / (6.25 - w * w)):.4f}    {a_ - b_:.4f}", flush=True)


def _fdtd(src, wp2, L=70.0, dx=0.02, T=200.0, w0=2.0, gamma=0.02, wc=0.0, b=0.0, two=False, rec=(), lock=(), lock_from=0.0, hann=False):
    """The light-and-electrons grid of H30, general: E and H on a 1D grid (c = 1), electrons on springs in
    every cell where wp2(x) > 0 (P'' = -w0^2 P - gamma P' + wp2 E - b P^3, and with two polarisations a
    magnetic field along the beam turns their motion: + wc Jz for y, - wc Jy for z). src(t) is added at
    x = 6. Returns x, the recorded E and P at the cells `rec`, the lock-in sums of E and P at each frequency
    in `lock`, and the number of summed steps."""
    dt = 0.5 * dx
    x = dx * np.arange(int(L / dx))
    sig = np.where(x > L - 15, 3.0 * ((x - (L - 15)) / 15) ** 3, 0.0)
    sig[x < 3] = 3.0 * ((3 - x[x < 3]) / 3) ** 3
    sh = 0.5 * (sig[1:] + sig[:-1])
    med = wp2(x)
    on = (med > 0).astype(float)
    nc = 2 if two else 1
    E = np.zeros((nc, len(x))); H = np.zeros((nc, len(x) - 1)); P = np.zeros_like(E); J = np.zeros_like(E)
    steps = int(T / dt)
    rec = list(rec)
    sE = np.zeros((steps, len(rec))); sP = np.zeros((steps, len(rec)))
    accE = {w: np.zeros((nc, len(x)), complex) for w in lock}
    accP = {w: np.zeros((nc, len(x)), complex) for w in lock}
    count = 0
    si = int(6.0 / dx)
    for s in range(steps):
        t = s * dt
        H -= dt / dx * (E[:, 1:] - E[:, :-1]) + dt * sh * H
        force = -w0 * w0 * P - gamma * J + med * E
        if b:
            force -= b * P ** 3
        if two and wc:
            force[0] += wc * J[1]
            force[1] -= wc * J[0]
        J += dt * on * force
        P += dt * J
        E[:, 1:-1] -= dt / dx * (H[:, 1:] - H[:, :-1]) + dt * J[:, 1:-1] + dt * sig[1:-1] * E[:, 1:-1]
        E[:, si] += dt * np.atleast_1d(src(t))
        if rec:
            sE[s] = E[0, rec]; sP[s] = P[0, rec]
        if lock and t >= lock_from:
            wt = 2 * np.sin(np.pi * (t - lock_from) / (T - lock_from)) ** 2 if hann else 1.0   # Hann: no leakage
            count += 1
            for w in lock:
                ph = wt * np.exp(-1j * w * t)
                accE[w] += E * ph; accP[w] += P * ph
    return x, sE, sP, accE, accP, count, dt


def _n_lorentz(w, w0=2.0, wp2=1.0):
    return np.sqrt(1 + wp2 / (w0 * w0 - w * w))


def front():
    """H32: above the spring frequency the crests move faster than light (n = 0.894 at omega = 3), but a
    signal switched on at t = 0 cannot: the electrons only start to swing when the light reaches them.
    Prediction: the very first front reaches x = 30 at the same moment with and without the medium (24
    after the switch-on 24 units away, up to the grid's smearing), the main signal later, at the group
    velocity; the phase velocity would have it there at 21.9."""
    w = 3.0
    i30 = int(30 / 0.02)
    out = {}
    for label, wp2 in (("vacuum", lambda x: 0 * x), ("medium", lambda x: (x >= 10).astype(float))):
        x, sE, _, _, _, _, dt = _fdtd(lambda t: np.sin(w * t), wp2, T=70.0, w0=2.0, rec=[i30])
        e = np.abs(sE[:, 0])
        steady = e[int(55 / dt):].max()
        out[label] = [np.argmax(e > f * steady) * dt for f in (1e-6, 1e-4, 1e-2, 0.5)]
        print(f"{label}: first reaches 1e-6, 1e-4, 1e-2, 0.5 of its steady size at t = " +
              ", ".join(f"{v:.2f}" for v in out[label]), flush=True)
    n = _n_lorentz(w)
    ng = n + w * w / (n * (4 - w * w) ** 2)
    print(f"light speed: 24.00; phase velocity (n = {n:.4f}): {4 + 20 * n:.2f}; group velocity (n_g = {ng:.4f}): {4 + 20 * ng:.2f}")


def slow_light(widths=(25.0, 60.0), omegas=(1.0, 1.5, 1.8)):
    """H33: a pulse (envelope width 25 in time) near the spring frequency moves at c / n_g with
    n_g = n + omega dn/domega, much slower than c / n. Measured from the energy's centre of arrival at
    x = 15 and 35, inside the medium."""
    i1, i2 = int(15 / 0.02), int(35 / 0.02)
    print("omega   n        n_g predicted   n_g measured (from the pulse's arrival), pulse widths " + ", ".join(f"{s_:g}" for s_ in widths))
    for w in omegas:
        n = _n_lorentz(w)
        ng = n + w * w / (n * (4 - w * w) ** 2)
        got = []
        for wid in widths:
            t0 = 4 * wid
            x, sE, _, _, _, _, dt = _fdtd(lambda t: np.exp(-0.5 * ((t - t0) / wid) ** 2) * np.sin(w * t),
                                          lambda x: (x >= 10).astype(float), T=t0 + 4 * wid + 30 * ng + 20, rec=[i1, i2])
            t = dt * np.arange(len(sE))
            c1, c2 = [np.sum(t * sE[:, k] ** 2) / np.sum(sE[:, k] ** 2) for k in (0, 1)]
            got.append((c2 - c1) / 20)
        print(f"{w:4.1f}    {n:.4f}   {ng:.4f}          " + "   ".join(f"{g:.4f}" for g in got), flush=True)


def kramers_kronig():
    """H34: the electrons answer only after they are pushed, so the response chi = P / E at a point inside
    the medium (from one broadband flash) must satisfy Re chi(w) = (2/pi) PV int w' Im chi(w') / (w'^2 - w^2):
    the absorption at all frequencies fixes the refraction at each. Damping 0.3 so that the absorption
    line is broad."""
    i = int(12 / 0.02)
    wd = 0.15
    x, sE, sP, _, _, _, dt = _fdtd(lambda t: -(t - 2) / wd * np.exp(-0.5 * ((t - 2) / wd) ** 2),
                                   lambda x: (x >= 10).astype(float), T=300.0, gamma=0.3, rec=[i])
    Ef, Pf = np.fft.rfft(sE[:, 0]), np.fft.rfft(sP[:, 0])
    w = 2 * np.pi * np.fft.rfftfreq(len(sE), dt)
    sel = (w > 0) & (w < 6.0)
    w, chi = w[sel], np.conj(Pf[sel] / Ef[sel])                   # e^{+i w t} convention: Im chi > 0 absorbs
    im = chi.imag
    Om = w[-1]
    print("omega   Re chi measured   Re chi from the absorption alone (Kramers-Kronig)   Re chi of one electron")
    for w1 in (0.5, 1.0, 1.5, 1.8, 2.2, 2.6, 3.0, 4.0):
        j = int(np.argmin(abs(w - w1))); w1 = w[j]
        num = w * im - w1 * im[j]
        den = w * w - w1 * w1
        f = np.where(np.abs(den) > 1e-12, num / np.where(den == 0, 1, den), 0.0)
        f[j] = 0.5 * (f[j - 1] + f[j + 1])
        kk = (2 / np.pi) * (np.trapezoid(f, w) + w1 * im[j] * np.log((Om - w1) / (Om + w1)) / (2 * w1))
        one = (1 / (4 - w1 * w1 - 0.3j * w1)).real
        print(f"{w1:5.2f}   {chi.real[j]:+.4f}           {kk:+.4f}                                              {one:+.4f}", flush=True)


def bragg():
    """H35: thin sheets of electrons 1 apart, held by stiff springs (w0 = 20, far from any resonance here),
    40 of them. Averaged, they are a medium with n = sqrt(1 + 84 / (400 - w^2)) ~ 1.1. Prediction: where
    a half wavelength fits between the sheets (w ~ pi / (n d) ~ 2.9) the light is turned back, although
    nothing resonates; the transmission follows the transfer matrix of the sheets."""
    d, N, A, w0 = 1.0, 40, 84.0, 20.0
    dx = 0.02
    sheets = 10.0 + d * np.arange(N)
    idx = np.round(sheets / dx).astype(int)
    def wp2(x):
        m = np.zeros_like(x); m[idx] = A / dx; return m
    i_out = int(54 / dx)
    print("omega   transmitted (grid)   transfer matrix   half wavelength / spacing")
    for w in (0.5, 1.0, 2.0, 2.5, 2.7, 2.8, 2.85, 2.9, 2.95, 3.0, 3.1, 3.3, 4.0):
        T = 150.0 + 40 * 2 * np.pi / w
        amp = []
        for m in (wp2, lambda x: 0 * x):
            x, _, _, accE, _, cnt, _ = _fdtd(lambda t: np.sin(w * t), m, T=T, w0=w0, gamma=0.0, lock=(w,), lock_from=T - 20 * 2 * np.pi / w)
            amp.append(abs(accE[w][0, i_out]))
        alpha = A / (w0 * w0 - w * w)
        M = np.eye(2, dtype=complex)
        prop = np.array([[np.cos(w * d), np.sin(w * d) / w], [-w * np.sin(w * d), np.cos(w * d)]])
        kick = np.array([[1, 0], [-w * w * alpha, 1]])
        for j in range(N):
            M = kick @ M
            if j < N - 1:
                M = prop @ M
        a = np.array([[M[0, 0] - 1j * w * M[0, 1], -1], [M[1, 0] - 1j * w * M[1, 1], -1j * w]])
        rhs = -np.array([M[0, 0] + 1j * w * M[0, 1], M[1, 0] + 1j * w * M[1, 1]])
        r, t = np.linalg.solve(a, rhs)
        nbar = np.sqrt(1 + A / d / (w0 * w0 - w * w))
        print(f"{w:5.2f}   {amp[0] / amp[1]:.4f}               {abs(t):.4f}            {np.pi / (w * nbar) / d:.3f}", flush=True)


def faraday():
    """H36: a magnetic field along the beam makes the shaken electrons circle (cyclotron frequency 0.2);
    right and left circular light get n^2 = 1 + wp^2 / (w0^2 - w^2 -+ w wc), and a linearly polarised beam
    turns by (k+ - k-) / 2 per unit length."""
    w, wc = 1.0, 0.2
    for wcx in (0.0, wc):
        T = 150.0 + 40 * 2 * np.pi / w
        x, _, _, accE, _, _, _ = _fdtd(lambda t: np.array([np.sin(w * t), 0.0]), lambda x: (x >= 10).astype(float),
                                       T=T, two=True, wc=wcx, lock=(w,), lock_from=T - 20 * 2 * np.pi / w)
        Y, Z = accE[w]
        sel = (x > 14) & (x < 30)
        k = []
        for c in (Y - 1j * Z, Y + 1j * Z):
            k.append(-np.polyfit(x[sel], np.unwrap(np.angle(c[sel])), 1)[0])
        ang = np.degrees(np.unwrap(np.angle((Y + 1j * Z)[sel] / (Y - 1j * Z)[sel])) / 2)
        rate = np.polyfit(x[sel], ang, 1)[0]
        print(f"field {wcx}: n of the two circular waves {k[0] / w:.5f}, {k[1] / w:.5f}; polarisation turns {rate:+.4f} deg per unit length", flush=True)
    npl, nmi = np.sqrt(1 + 1 / (4 - w * w - w * wc)), np.sqrt(1 + 1 / (4 - w * w + w * wc))
    print(f"predicted: n = {npl:.5f}, {nmi:.5f}; turning {np.degrees(w * (npl - nmi) / 2):.4f} deg per unit length")


def harmonics():
    """H37: springs that stiffen when stretched (force -w0^2 P - b P^3, b = 0.1) driven at omega = 0.6:
    the electrons radiate light at 3 omega, growing as the cube of the field (cos^3 = (3 cos + cos 3)/4),
    and the light changes its own index: the spring is stiffened on average by (3/4) b P0^2, so
    n^2 = 1 + wp^2 / (w0^2 + (3/4) b P0^2 - w^2)."""
    w = 0.6
    T = 150.0 + 40 * 2 * np.pi / w
    i = int(12 / 0.02)
    rows = []
    print("source    field at omega   at 3 omega   ratio 3w / w^3   n measured   n predicted (Kerr)   n linear")
    for Asrc in (50.0, 100.0, 200.0, 400.0):
        x, _, _, accE, accP, cnt, _ = _fdtd(lambda t: Asrc * np.sin(w * t) * min(t / 30, 1), lambda x: (x >= 10).astype(float),
                                            T=T, b=0.1, lock=(w, 3 * w), lock_from=T - 20 * 2 * np.pi / w, hann=True)
        E1 = 2 * abs(accE[w][0, i]) / cnt
        E3 = 2 * abs(accE[3 * w][0, i]) / cnt
        sel = (x > 14) & (x < 30)
        n = -np.polyfit(x[sel], np.unwrap(np.angle(accE[w][0, sel])), 1)[0] / w
        P0 = 2 * np.mean(np.abs(accP[w][0, sel])) / cnt
        nk = np.sqrt(1 + 1 / (4 + 0.75 * 0.1 * P0 ** 2 - w * w))
        rows.append((E1, E3))
        print(f"{Asrc:5.0f}     {E1:.4f}           {E3:.2e}     {E3 / E1 ** 3:.3e}        {n:.5f}      {nk:.5f}             {_n_lorentz(w):.5f}", flush=True)
    s = np.polyfit(np.log([r[0] for r in rows]), np.log([r[1] for r in rows]), 1)[0]   # Hann-weighted lock-in
    print(f"the 3 omega light grows as the field to the power {s:.3f} (predicted 3)")


def orbit_timing(n0=30, sigma=2.5, Z1=0.8):
    """H18b: does it matter where in its orbit the electron is when the nucleus changes? A packet of s states
    around n0 = 30 swings in and out between the nucleus and its outer turning point (Kepler period
    2 pi n0^3); the charge drops suddenly from 1 to 0.8 (as when a nucleus loses charge in a decay).
    Classically the electron is torn loose only if it is closer than r = 0.4 n0^2 = 360 when the change
    comes (its energy -1/2n0^2 + 0.2/r is then above 0), which a radial orbit spends 4.0 % of its time.
    Prediction: the share torn loose is large when the packet is at the nucleus and near 0 when it is far
    out, and a stationary state (pure n = 30) gives the orbit average."""
    from scipy.linalg import eigh_tridiagonal
    h = 0.25
    lo, hi = n0 - 8, n0 + 8
    R = 3.5 * hi ** 2
    r = h * np.arange(1, int(R / h))
    off = np.full(len(r) - 1, -0.5 / h ** 2)
    e, v = eigh_tridiagonal(1 / h ** 2 - 1 / r, off, select="i", select_range=(lo - 1, hi - 1))
    eb, vb = eigh_tridiagonal(1 / h ** 2 - Z1 / r, off, select="v", select_range=(-10.0, 0.0))
    B = vb.T @ v                                                   # overlaps with the bound states of charge Z1
    Rm = (v * r[:, None]).T @ v
    n = np.arange(lo, hi + 1)
    c = np.exp(-0.5 * ((n - n0) / sigma) ** 2); c /= np.linalg.norm(c)
    T = 2 * np.pi * n0 ** 3
    a = n0 ** 2 * 1.0
    eta = np.linspace(0, 2 * np.pi, 200001)
    tcl = np.sqrt(a ** 3) * (eta - np.sin(eta)); rcl = a * (1 - np.cos(eta))
    frac = np.mean((rcl[:-1] < (Z1 - 1 + 1) * 0 + (1 - Z1) * 2 * n0 ** 2) * np.diff(tcl)) / np.mean(np.diff(tcl))
    pure = 1 - np.sum(B[:, n0 - lo] ** 2)
    print(f"{len(eb)} bound states of charge {Z1} on the grid; classical share of time inside r = {(1 - Z1) * 2 * n0 ** 2:.0f}: {frac:.4f}")
    print(f"pure n = {n0} (no position in the orbit): torn loose {pure:.4f}")
    print("time / Kepler period   mean r of the packet   torn loose")
    rows = []
    for f in list(np.linspace(0, 1, 17)) + [3.0, 6.0, 1e9]:
        if f > 1e8:
            continue
        t = f * T
        psi = c * np.exp(-1j * e * t)
        loose = 1 - np.sum(np.abs(B @ psi) ** 2)
        mr = np.real(psi.conj() @ Rm @ psi)
        rows.append((f, mr, loose))
        print(f"{f:8.4f}               {mr:8.1f}               {loose:.4f}", flush=True)
    return rows


def zeno_leak():
    """H28b: the leak after one check, against the time to the next. The left-well state of H28, checked
    sharply (cut at x = 0) or checked for being in that state; then left alone for dt (exact evolution
    from the grid's eigenstates). Prediction: the sharp cut leaves a step in the wave function, which leaks
    as sqrt(dt) at short times; the well-state check leaks as dt^2 (so N checks lose N (T/N)^2 -> 0)."""
    b, h = 1.5, 0.01
    x = np.arange(-4, 4 + h / 2, h)
    V = (x * x - b * b) ** 2
    Hm = np.diag(1 / h ** 2 + V) + np.diag(np.full(len(x) - 1, -0.5 / h ** 2), 1) + np.diag(np.full(len(x) - 1, -0.5 / h ** 2), -1)
    E, U = np.linalg.eigh(Hm)
    left = (U[:, 0] + U[:, 1]) / np.sqrt(2)
    if np.sum(left[x < 0] ** 2) < 0.5:
        left = (U[:, 0] - U[:, 1]) / np.sqrt(2)
    cut = np.where(x < 0, left, 0.0); cut /= np.linalg.norm(cut)
    print(f"step left at x = 0 by the cut: {abs(cut[np.argmin(abs(x)) - 1]):.2e} (wave function peak {abs(cut).max():.2f})")
    ev = lambda psi, t: U @ (np.exp(-1j * E * t) * (U.T @ psi))
    print("dt          leak, sharp check    leak, well-state check")
    dts = np.logspace(-3, 1, 13)
    ls, lw = [], []
    for dt in dts:
        p1 = ev(cut, dt); p2 = ev(left.astype(complex), dt)
        ls.append(np.sum(np.abs(p1[x >= 0]) ** 2)); lw.append(1 - abs(left @ p2) ** 2)
        print(f"{dt:8.4f}    {ls[-1]:.3e}            {lw[-1]:.3e}", flush=True)
    for lo_, hi_ in ((1e-3, 1e-2), (1e-2, 1e-1), (1e-1, 1.0)):
        m = (dts >= lo_ * 0.99) & (dts <= hi_ * 1.01)
        print(f"slope of log(leak) against log(dt) for dt {lo_:g}-{hi_:g}: sharp {np.polyfit(np.log(dts[m]), np.log(ls)[m] if False else np.log(np.array(ls)[m]), 1)[0]:.3f}, "
              f"well state {np.polyfit(np.log(dts[m]), np.log(np.array(lw)[m]), 1)[0]:.3f}")


def ddmu_study():
    """Why was ddμ 2.7 errors high (+2.06 +- 0.76 milli-units at step 0.02, 3000 walkers, one seed)?
    The walker energy has two known upward shifts: the time step (falling to 0 with the step) and the fixed
    population (falling as 1/walkers). Three seeds per setting; the three muonic ions at steps 0.02 and
    0.01, ddμ also at 0.04 and 0.005 and with 10 000 walkers."""
    U, spline = tb.curve()
    runs = [(nm, st, 3000) for nm in ("ppμ", "ddμ", "ttμ") for st in (0.02, 0.01)]
    runs += [("ddμ", 0.04, 3000), ("ddμ", 0.005, 3000), ("ddμ", 0.02, 10000)]
    print("system   step    walkers   energy - published (milli-units), seeds 21, 22, 23    mean")
    for name, step, walkers in runs:
        _, M, published, _ = tb.SYSTEMS[name]
        _, r0, sigma = tb.vibration(U, M)
        got = []
        for seed in (21, 22, 23):
            e, err = diffusion_mc.particles_energy((M, M, 1.0), (1, 1, -1), tb.guess(M, r0, sigma, 1.05, toward=0.15), step, 1.5, 5.0,
                                                   walkers=walkers, duration=400.0, seed=seed, shared=(0, 1, 2, 1.05))[:2]
            got.append((1e3 * (e - published), 1e3 * err))
        m = np.mean([g[0] for g in got]); se = np.sqrt(np.sum([g[1] ** 2 for g in got])) / 3
        print(f"{name:5s}   {step:.3f}   {walkers:6d}    " + "   ".join(f"{g[0]:+.2f}({g[1]:.2f})" for g in got) + f"    {m:+.2f}({se:.2f})", flush=True)


def anti_zeno_weak():
    """H25b: in H25 the band around the level gave a rate up to 0.64, above the golden-rule value 0.50, and
    falling again at long intervals. Suspected cause: the coupling (rate 0.5) is a quarter of the band
    width (2), so the decay is not a clean exponential. Prediction: with weaker coupling the rate at
    intervals between the band's own time (~1/width) and the decay time approaches the golden rule from
    below, without the overshoot."""
    M = 400
    e = np.linspace(-1.0, 1.0, M)
    for c in (0.02, 0.01, 0.005):
        H = np.diag(np.concatenate([[0.0], e]))
        H[0, 1:] = H[1:, 0] = c
        w, V = np.linalg.eigh(H)
        golden = 2 * np.pi * c * c * M / 2.0
        out = []
        for tau in (0.3, 1, 3, 10, 30, 100, 300):
            amp = np.sum(V[0] ** 2 * np.exp(-1j * w * tau))
            out.append(-np.log(abs(amp) ** 2) / tau / golden)
        print(f"coupling {c}: golden rate {golden:.4f} (= {golden / 2:.3f} of the band width); rate / golden rate at tau = 0.3, 1, 3, 10, 30, 100, 300: " +
              ", ".join(f"{r:.3f}" for r in out), flush=True)


def massive_light():
    """H38: mass from a field that fills space. Light in a sea of free electrons (springs of strength 0:
    a plasma with frequency wp = 1) should behave exactly as a particle of mass wp: omega^2 = k^2 + wp^2
    (E^2 = p^2 c^2 + m^2 c^4 with hbar = c = 1), a pulse moving at k / omega < c (as a massive particle at
    momentum p and energy E, v = p c^2 / E), and nothing below omega = wp (not enough energy for the rest
    mass). The same form as a particle that gets its mass from the Higgs field."""
    i1, i2 = int(15 / 0.02), int(35 / 0.02)
    print("omega (energy)   k (momentum) measured   omega^2 - k^2 (mass^2)   pulse speed measured   k / omega")
    for w in (1.1, 1.3, 1.6, 2.0, 3.0):
        n = light_in_matter(w, w0=0.0, wp=1.0, gamma=0.002)[0]
        k = n * w
        wid = 60.0
        t0 = 4 * wid
        x, sE, _, _, _, _, dt = _fdtd(lambda t: np.exp(-0.5 * ((t - t0) / wid) ** 2) * np.sin(w * t),
                                      lambda x: (x >= 10).astype(float), T=t0 + 4 * wid + 30 / max(n, 0.2) + 20, w0=0.0, gamma=0.002, rec=[i1, i2])
        t = dt * np.arange(len(sE))
        c1, c2 = [np.sum(t * sE[:, j] ** 2) / np.sum(sE[:, j] ** 2) for j in (0, 1)]
        print(f"{w:4.1f}             {k:.4f}                  {w * w - k * k:.4f}                   {20 / (c2 - c1):.4f}                 {k / w:.4f}", flush=True)
    _, a, _ = light_in_matter(0.8, w0=0.0, wp=1.0, gamma=0.002, fit=(10.2, 12.0))
    print(f"omega 0.8, below the mass: the field dies away inside by {a:.3f} per unit length (sqrt(wp^2 - omega^2) = {np.sqrt(1 - 0.64):.3f})")


def vacuum_light():
    """H39: empty space as a medium. To lowest order the vacuum of quantum electrodynamics adds
    (2 alpha^2 / 45 m^4) [(E^2 - B^2)^2 + 7 (E.B)^2] to the Lagrangian (Heaviside-Lorentz, hbar = c = 1;
    coefficient checked against the Wikipedia article "Euler-Heisenberg Lagrangian"). With fields in units
    of the critical field E_c = m^2 / e this is a (E^2 - B^2)^2 + 7a (E.B)^2 with a = alpha / 90 pi. A weak
    probe along x on a strong background: D and H linearised, Maxwell's equations n x x dH = -dD solved for
    the two polarisations. Predictions: in a static field across the beam n - 1 = (4 or 7) a B^2 / 2 per
    polarisation...; head-on against a light beam four times the static value; a beam moving the same way
    changes nothing, and a single beam never acts on itself (both invariants E^2 - B^2 and E.B are zero)."""
    from scipy import constants as C
    alpha = C.fine_structure
    def shifts(E0, B0):
        xh = np.array([1.0, 0, 0])
        F0 = 0.5 * (E0 @ E0 - B0 @ B0); G0 = E0 @ B0
        def M(a):
            cols = []
            for e in (np.array([0, 1.0, 0]), np.array([0, 0, 1.0])):
                b = np.cross(xh, e)                                          # n = 1
                dF = E0 @ e - B0 @ b; dG = E0 @ b + B0 @ e
                dD = (1 + 8 * a * F0) * e + 8 * a * dF * E0 + 14 * a * (dG * B0 + G0 * b)
                dH = (1 + 8 * a * F0) * b + 8 * a * dF * B0 - 14 * a * (dG * E0 + G0 * e)
                cols.append((np.cross(xh, dH) + dD)[1:])
            return np.array(cols).T
        M1 = (M(1e-3) - M(0.0)) / 1e-3                                       # M(n=1) is linear in a
        lam = np.linalg.eigvalsh(0.5 * (M1 + M1.T))
        return lam / 2                                                       # n - 1 = a lambda / 2 (B0 = 1)
    cases = (("static magnetic field across the beam", np.zeros(3), np.array([0, 0, 1.0])),
             ("light beam head-on (moving -x)", np.array([0, 1.0, 0]), np.array([0, 0, -1.0])),
             ("light beam moving the same way (+x)", np.array([0, 1.0, 0]), np.array([0, 0, 1.0])))
    print("background (field 1 in units of E_c)        (n - 1) / (alpha/90pi), the two polarisations")
    for label, E0, B0 in cases:
        print(f"{label:44s} {shifts(E0, B0)[0]:.4f}, {shifts(E0, B0)[1]:.4f}")
    m, e, hbar, c = C.m_e, C.e, C.hbar, C.c
    Ec = m * m * c ** 3 / (e * hbar)
    print(f"critical fields: E_c = {Ec:.3e} V/m, B_c = {Ec / c:.3e} T")
    a = alpha / (90 * np.pi)
    lam = 0.8e-6
    for I in (1e22, 1e23):
        E0 = np.sqrt(2 * I * 1e4 / (c * C.epsilon_0))
        dn = shifts(np.array([0, 1.0, 0]), np.array([0, 0, -1.0]))[1] * a * (E0 / Ec) ** 2
        print(f"laser {I:.0e} W/cm^2 (peak field {E0:.2e} V/m = {E0 / Ec:.1e} E_c): head-on n - 1 = {dn:.2e}; "
              f"phase shift pi after {lam / (2 * dn):.2e} m")
    for B in (2.5, 1e9, 1e11):
        d = shifts(np.zeros(3), np.array([0, 0, 1.0])) * a * (B * c / Ec) ** 2
        print(f"magnetic field {B:.1e} T: n - 1 = {d[0]:.2e} and {d[1]:.2e}" + ("  (beyond the weak-field form)" if B * c / Ec > 0.3 else ""))


def resampling():
    """The walkers held at a fixed number by redrawing the whole population with replacement nearly every
    step (the original rule in walk.rs) lose variety at a rate set by the number of steps, not by the
    time: a population bias that grows as the step shrinks (ddμ: +0.45, +1.27, +2.53 milli at steps 0.04,
    0.02, 0.01). Prediction: systematic resampling (one shared offset, exactly the right number, each
    walker's count its weight rounded) removes the growth with 1/step; positronium with a too narrow guess
    (slope -1.0, exact -1/4) loses most of its bias at 300 walkers."""
    lib = mesh_ci.kernel()
    U, spline = tb.curve()
    _, M, published, _ = tb.SYSTEMS["ddμ"]
    _, r0, sigma = tb.vibration(U, M)
    for mode, label in ((1, "systematic"), (0, "original")):
        lib.walk_resample(mode)
        for step in (0.04, 0.02, 0.01):
            if mode == 0 and step != 0.01:
                continue                                             # the original rule is in ddmu_study
            got = []
            for seed in (21, 22, 23):
                e, err = diffusion_mc.particles_energy((M, M, 1.0), (1, 1, -1), tb.guess(M, r0, sigma, 1.05, toward=0.15), step, 1.5, 5.0,
                                                       walkers=3000, duration=400.0, seed=seed, shared=(0, 1, 2, 1.05))[:2]
                got.append((1e3 * (e - published), 1e3 * err))
            m = np.mean([g[0] for g in got]); se = np.sqrt(np.sum([g[1] ** 2 for g in got])) / 3
            print(f"{label:10s} ddμ step {step:.3f}: " + "   ".join(f"{g[0]:+.2f}({g[1]:.2f})" for g in got) + f"    mean {m:+.2f}({se:.2f}) milli", flush=True)
        for walkers in (3000, 300):
            e, err, _ = diffusion_mc.particles_energy((1, 1), (-1, 1), {(0, 1): (-0.5, 1.0, -1.0)}, 0.02, 2.0, 4.0, walkers=walkers,
                                                      duration=400.0 if walkers == 3000 else 4000.0, seed=3)
            print(f"{label:10s} positronium, guess too narrow, {walkers} walkers: {1e3 * (e + 0.25):+.2f} ± {1e3 * err:.2f} milli", flush=True)
    lib.walk_resample(1)


def _eh_run(pulses, a, L=80.0, dx=0.02, T=40.0, probe_at=None):
    # (dx can be halved to check the grid)
    """1D light with the Euler-Heisenberg term for one polarisation (E along y, B along z, so E.B = 0):
    D = E (1 + 4a (E^2 - B^2)), H = B (1 + 4a (E^2 - B^2)), dB/dt = -dE/dx, dD/dt = -dH/dx. `pulses` is a
    list of (shape(x), direction +1/-1). Returns the E field recorded at x = probe_at over time."""
    dt = 0.5 * dx
    x = dx * np.arange(int(L / dx)); xh = x[:-1] + dx / 2
    E = np.zeros_like(x); B = np.zeros_like(xh)
    for f, d in pulses:
        E += f(x)
        B += d * f(xh + d * dt / 2)                 # B half a step behind, moving with the pulse
    D = E * (1 + 4 * a * (E ** 2 - np.interp(x, xh, B) ** 2))
    ip = int(probe_at / dx)
    rec = np.zeros(int(T / dt))
    for s in range(len(rec)):
        Eh = 0.5 * (E[1:] + E[:-1])
        B -= dt / dx * (E[1:] - E[:-1])
        Hh = B * (1 + 4 * a * (Eh ** 2 - B ** 2))
        D[1:-1] -= dt / dx * (Hh[1:] - Hh[:-1])
        Bi = np.interp(x, xh, B)
        for _ in range(4):
            E = D / (1 + 4 * a * (E ** 2 - Bi ** 2))
        rec[s] = E[ip]
    return rec, dt


def light_on_light():
    """H40: a weak probe (omega = 10) and a strong unipolar pump pulse in the vacuum of H39, with the
    coefficient blown up (a = 1e-3) so that the effect is visible. Prediction: head-on the probe is
    delayed in phase by 8 a omega int E_pump^2 dx (n - 1 = 16 a E^2 for the probe polarised along the pump,
    the pump passing it at twice the speed of light), proportional to the pump's intensity; moving the same
    way, overlapping all the time, nothing; and the pump alone keeps its shape (it does not act on itself)."""
    a, w, A0 = 1e-3, 10.0, 1e-3
    probe = lambda x0: (lambda x: A0 * np.exp(-0.5 * ((x - x0) / 3.0) ** 2) * np.sin(w * (x - x0)))
    pump = lambda x0, A: (lambda x: A * np.exp(-0.5 * ((x - x0) / 2.0) ** 2))
    T = 40.0
    ref, dt = _eh_run([(probe(20), +1)], a, T=T, probe_at=55)
    t = dt * np.arange(len(ref))
    def phase(sig):
        win = np.exp(-0.5 * ((t - t[np.argmax(np.abs(ref))]) / 3.0) ** 2)
        return np.angle(np.sum(win * sig * np.exp(-1j * w * t)))
    print("case                                 pump size   phase delay of the probe   predicted")
    for A in (1.0, 2.0):
        both, _ = _eh_run([(probe(20), +1), (pump(45, A), -1)], a, T=T, probe_at=55)
        alone, _ = _eh_run([(pump(45, A), -1)], a, T=T, probe_at=55)
        d = -(phase(both - alone) - phase(ref))
        pred = 8 * a * w * A * A * 2.0 * np.sqrt(np.pi)
        print(f"head-on                              {A:.1f}         {d:+.5f}                   {pred:+.5f}", flush=True)
    for A in (1.0, 2.0):
        both, _ = _eh_run([(probe(20), +1), (pump(20, A), +1)], a, T=T, probe_at=55)
        alone, _ = _eh_run([(pump(20, A), +1)], a, T=T, probe_at=55)
        d = -(phase(both - alone) - phase(ref))
        print(f"same way, overlapping all the time   {A:.1f}         {d:+.5f}                   +0.00000", flush=True)
    alone, _ = _eh_run([(pump(20, 2.0), +1)], a, T=T, probe_at=55)
    lin, _ = _eh_run([(pump(20, 2.0), +1)], 0.0, T=T, probe_at=55)
    print(f"the pump alone after 35 units, largest change against no vacuum term: {np.max(np.abs(alone - lin)):.2e} (pump size 2)")


def disorder(trials=400):
    """H44: the sheets of H35 (40 of them, stiff springs) at random spacings (uniform 0.5 to 1.5, mean 1)
    instead of 1 apart. Prediction: in one dimension the light is damped exponentially with the number of
    sheets at every frequency, also where the ordered stack is clear; with phases fully random between
    sheets, <ln T> per sheet = ln T1 of one sheet (the random-phase rule, from memory). The grid checks the
    transfer matrix for one random stack."""
    A, w0, dx = 84.0, 20.0, 0.02
    rng = np.random.default_rng(5)
    def tm(w, pos):
        alpha = A / (w0 * w0 - w * w)
        M = np.eye(2, dtype=complex)
        for j, p in enumerate(pos):
            M = np.array([[1, 0], [-w * w * alpha, 1]]) @ M
            if j < len(pos) - 1:
                d = pos[j + 1] - p
                M = np.array([[np.cos(w * d), np.sin(w * d) / w], [-w * np.sin(w * d), np.cos(w * d)]]) @ M
        den = 1j * w * (M[0, 0] + M[1, 1]) + M[1, 0] - w * w * M[0, 1]     # t = 2ik / den (det M = 1)
        return 4 * w * w / abs(den) ** 2
    pos = 10.0 + np.concatenate([[0], np.cumsum(rng.uniform(0.5, 1.5, 39))])
    idx = np.round(pos / dx).astype(int)
    def wp2(x):
        m = np.zeros_like(x); m[idx] = A / dx; return m
    print("one random stack of 40, grid against transfer matrix (transmitted power):")
    for w in (1.0, 4.0):
        T = 150.0 + 40 * 2 * np.pi / w
        amp = []
        for m in (wp2, lambda x: 0 * x):
            x, _, _, accE, _, _, _ = _fdtd(lambda t: np.sin(w * t), m, L=80.0, T=T, w0=w0, gamma=0.0, lock=(w,), lock_from=T - 20 * 2 * np.pi / w)
            amp.append(abs(accE[w][0, int(62 / dx)]))
        print(f"   omega {w}: grid {(amp[0] / amp[1]) ** 2:.4f}, matrix {tm(w, pos):.4f}", flush=True)
    print("omega   one sheet ln T1   <ln T> per sheet, random (N = 10, 20, 40, 80)        ordered, N = 80")
    for w in (1.0, 2.0, 4.0, 5.0):
        lnT1 = np.log(tm(w, [0.0]))
        per = []
        for N in (10, 20, 40, 80):
            vals = [np.log(tm(w, np.concatenate([[0], np.cumsum(rng.uniform(0.5, 1.5, N - 1))]))) for _ in range(trials)]
            per.append(np.mean(vals) / N)
        print(f"{w:4.1f}    {lnT1:+.5f}          " + "  ".join(f"{p:+.5f}" for p in per) + f"      T = {tm(w, np.arange(80.0)):.4f}", flush=True)


def mass_ramp():
    """H41: light in a plasma whose density rises along x (wp^2 = (x - 10) / 20 from x = 10) is a particle
    whose mass grows with x. Like a ball rolling up a hill it slows and turns where omega = wp(x), at
    x = 10 + 20 omega^2, and comes back after the delay 2 int omega / k dx = 80 omega^2 (plus 4 for the
    vacuum legs to x = 8 and back), the time a particle with energy omega and that mass takes."""
    i8 = int(8 / 0.02)
    print("omega   turning point   delay of the echo at x = 8 measured   particle")
    for w in (0.6, 0.8, 1.0):
        wid = 15.0
        t0 = 4 * wid
        x, sE, sP, _, _, _, dt = _fdtd(lambda t: np.exp(-0.5 * ((t - t0) / wid) ** 2) * np.sin(w * t),
                                       lambda x: np.clip((x - 10) / 20, 0, None), T=t0 + 8 * wid + 90 * w * w + 20, w0=0.0, gamma=0.0, rec=[i8])
        t = dt * np.arange(len(sE))
        e2 = sE[:, 0] ** 2
        split = t0 + 2 + 40 * w * w + 2                             # between the pulse going in and its echo
        c_in = np.sum((t * e2)[t < split]) / np.sum(e2[t < split])
        c_out = np.sum((t * e2)[t >= split]) / np.sum(e2[t >= split])
        print(f"{w:4.1f}    {10 + 20 * w * w:5.1f}           {c_out - c_in:7.2f}                               {4 + 80 * w * w:7.2f}", flush=True)


def freed_energy(n0=30, sigma=2.5, Z1=0.8, span=8, ecut=0.02, h=0.25, quiet=False):
    """H42: the part of the electron torn loose in H18b: its energy depends on where in the orbit the change
    came. Prediction (sudden change, each piece of the cloud keeping its place): a piece at r ends with the
    energy E0 + (1 - Z1)/r, so the freed part's mean energy is the average of that over the cloud inside
    r = 360, largest when the packet is at the nucleus."""
    from scipy.linalg import eigh_tridiagonal
    lo, hi = n0 - span, n0 + span
    R = 3.5 * hi ** 2
    r = h * np.arange(1, int(R / h))
    off = np.full(len(r) - 1, -0.5 / h ** 2)
    e, v = eigh_tridiagonal(1 / h ** 2 - 1 / r, off, select="i", select_range=(lo - 1, hi - 1))
    ef, vf = eigh_tridiagonal(1 / h ** 2 - Z1 / r, off, select="v", select_range=(0.0, ecut))
    F = vf.T @ v
    n = np.arange(lo, hi + 1)
    c = np.exp(-0.5 * ((n - n0) / sigma) ** 2); c /= np.linalg.norm(c)
    E0 = float(np.sum(c ** 2 * e))
    T = 2 * np.pi * n0 ** 3
    out = []
    if not quiet:
        print(f"{len(ef)} free states up to {ecut} on the grid")
        print("time / Kepler period   freed share   mean energy of the freed part (x 1e4)   each piece keeps its place (x 1e4)")
    for f in (0.375, 0.4375, 0.5, 0.5625, 0.625):
        psi_n = c * np.exp(-1j * e * f * T)
        amp = F @ psi_n
        p = np.abs(amp) ** 2
        cloud = np.abs(v @ psi_n) ** 2
        Ein = E0 + (1 - Z1) / r
        m = Ein > 0
        cl = np.sum(cloud[m] * Ein[m]) / np.sum(cloud[m])
        out.append((f, p.sum(), np.sum(p * ef) / p.sum()))
        if not quiet:
            print(f"{f:7.4f}                {p.sum():.4f}        {1e4 * np.sum(p * ef) / p.sum():7.3f}                                {1e4 * cl:7.3f}", flush=True)
    return out


def bloch():
    """H43: an electron in a crystal (V = V0 cos 2 pi x, V0 = 2, spacing 1) pushed by a constant force F.
    Prediction: instead of speeding up it swings back and forth with the period 2 pi / F (h / F a) and a
    peak-to-peak swing of W / F, W the width of its energy band, because it is Bragg-reflected (H35) when
    its momentum reaches the edge of the zone."""
    from scipy.linalg import solve_banded, eigh
    V0, F = 2.0, 0.05
    hc = 1 / 64
    xc = hc * np.arange(64)
    band = []
    for q in np.linspace(-np.pi, np.pi, 33):
        Hq = np.diag(1 / hc ** 2 + V0 * np.cos(2 * np.pi * xc)).astype(complex)
        for i in range(64):
            j = (i + 1) % 64
            ph = np.exp(1j * q * hc) if j == 0 else 1.0
            Hq[i, j] += -0.5 / hc ** 2 * (np.exp(1j * q) if j == 0 else 1.0)
            Hq[j, i] += -0.5 / hc ** 2 * (np.exp(-1j * q) if j == 0 else 1.0)
        band.append(np.linalg.eigvalsh(Hq)[0])
    W = max(band) - min(band)
    h = 0.02
    x = np.arange(-200, 200, h)
    V = V0 * np.cos(2 * np.pi * x) - F * x
    n = len(x)
    Hc = np.diag(1 / h ** 2 + V0 * np.cos(2 * np.pi * x[(x > -0.5) & (x < 0.5)]))
    cell = ((x >= -0.5) & (x < 0.5))
    m = cell.sum()
    Hcell = np.diag(1 / h ** 2 + V0 * np.cos(2 * np.pi * x[cell])) - 0.5 / h ** 2 * (np.eye(m, k=1) + np.eye(m, k=-1))
    Hcell[0, -1] = Hcell[-1, 0] = -0.5 / h ** 2
    u0 = np.linalg.eigh(Hcell)[1][:, 0]
    u0 *= np.sign(u0.sum())
    u = np.tile(u0, n // m + 1)[:n]
    start = np.argmin(np.abs(x - x[cell][0]))
    u = np.roll(np.tile(u0, n // m + 2), start % m)[:n]
    psi = (u * np.exp(-0.5 * (x / 20.0) ** 2)).astype(complex)
    psi /= np.linalg.norm(psi)
    dt = 0.02
    off = np.full(n - 1, -0.5 / h ** 2)
    ab = np.zeros((3, n), complex)
    ab[0, 1:] = 0.5j * dt * off; ab[1] = 1 + 0.5j * dt * (1 / h ** 2 + V); ab[2, :-1] = 0.5j * dt * off
    TB = 2 * np.pi / F
    steps = int(2 * TB / dt)
    xs = []
    for s_ in range(steps + 1):
        if s_ % 50 == 0:
            xs.append((s_ * dt, float(np.sum(x * np.abs(psi) ** 2))))
        rhs = (1 - 0.5j * dt * (1 / h ** 2 + V)) * psi
        rhs[:-1] -= 0.5j * dt * off * psi[1:]
        rhs[1:] -= 0.5j * dt * off * psi[:-1]
        psi = solve_banded((1, 1), ab, rhs)
    ts, xm = np.array(xs).T
    xm -= xm[0]
    first = ts < TB * 1.0
    k_back = np.argmin(np.abs(xm[ts > 0.5 * TB]))
    print(f"band width W = {W:.4f}; predicted period {TB:.2f}, swing W/F = {W / F:.2f}")
    print(f"measured: largest distance from the start {np.max(np.abs(xm)):.2f}, back at the start after {ts[ts > 0.5 * TB][np.argmin(np.abs(xm[(ts > 0.5 * TB) & (ts < 1.5 * TB)]))]:.2f}; "
          f"after two periods {xm[-1]:+.2f} from the start; a free electron would have gone {0.5 * F * (2 * TB) ** 2:.0f}")
    print("t:      " + "  ".join(f"{t:6.1f}" for t in ts[::8]))
    print("<x>-x0: " + "  ".join(f"{v:6.2f}" for v in xm[::8]))


def resampling_scaling():
    """H45: the bias of the original resampling should follow redraws per unit time divided by walkers,
    ~ 1 / (N tau); the systematic rule should be flat in tau. ddμ with 1000 walkers, both rules, steps 0.02
    and 0.01 (3000 and 10 000 walkers are in ddmu_study and resampling)."""
    lib = mesh_ci.kernel()
    U, spline = tb.curve()
    _, M, published, _ = tb.SYSTEMS["ddμ"]
    _, r0, sigma = tb.vibration(U, M)
    for mode, label in ((0, "original"), (1, "systematic")):
        lib.walk_resample(mode)
        for step in (0.02, 0.01):
            got = []
            for seed in (21, 22, 23):
                e, err = diffusion_mc.particles_energy((M, M, 1.0), (1, 1, -1), tb.guess(M, r0, sigma, 1.05, toward=0.15), step, 1.5, 5.0,
                                                       walkers=1000, duration=400.0, seed=seed, shared=(0, 1, 2, 1.05))[:2]
                got.append((1e3 * (e - published), 1e3 * err))
            m = np.mean([g[0] for g in got]); se = np.sqrt(np.sum([g[1] ** 2 for g in got])) / 3
            print(f"{label:10s} 1000 walkers, step {step:.3f}: " + "   ".join(f"{g[0]:+.2f}({g[1]:.2f})" for g in got) + f"    mean {m:+.2f}({se:.2f}) milli", flush=True)
    lib.walk_resample(1)


def zitter():
    """H46: a free Dirac particle in one dimension (hbar = c = m = 1, H = sigma_x k + sigma_z). Its velocity is
    sigma_x, whose square is 1: measured, it is always +-c. In the energy basis at momentum p its diagonal
    part is v = p/E (the drift) and its off-diagonal part 1/E = 1/gamma (the trembling), and v^2 + 1/gamma^2 = 1:
    the two motions share c like the sides of a right triangle (the light clock). A packet that is mostly
    positive energy (amplitude cos th) with a little negative energy (sin th) drifts at cos(2 th) v and
    trembles with speed amplitude sin(2 th) / gamma at the frequency 2E and position amplitude
    sin(2 th) / (2 gamma^2). Measured from <x>(t), exact evolution in Fourier space."""
    N, L = 2 ** 14, 2000.0
    x = (np.arange(N) - N / 2) * (L / N)
    k = 2 * np.pi * np.fft.fftfreq(N, L / N)
    E = np.sqrt(k * k + 1)
    th, sx = 0.2, 40.0
    print("p      drift / cos2th   v = p/E    trembling speed / sin2th   1/gamma    v^2 + (1/gamma)^2 measured   frequency / 2E   amplitude / predicted")
    for p in (0.0, 0.5, 1.0, 2.0, 5.0):
        Ep = np.sqrt(p * p + 1)
        def basis(kk):
            Ek = np.sqrt(kk * kk + 1)
            up = np.array([Ek + 1, kk]) / np.sqrt(2 * Ek * (Ek + 1))      # positive energy
            dn = np.array([-kk, Ek + 1]) / np.sqrt(2 * Ek * (Ek + 1))     # negative energy
            return up, dn
        env = np.exp(-0.5 * ((k - p) * sx) ** 2)
        up, dn = basis(k)
        c0 = env * (np.cos(th) * up + np.sin(th) * dn)                    # spinor per k, shape (2, N)
        ts = np.linspace(0, 6 * np.pi / Ep, 1201)                         # six trembling periods
        xm = []
        for t in ts:
            ph_up = np.exp(-1j * E * t); ph_dn = np.exp(1j * E * t)
            a_up = (up[0] * c0[0] + up[1] * c0[1]) * ph_up
            a_dn = (dn[0] * c0[0] + dn[1] * c0[1]) * ph_dn
            spin_k = a_up * up + a_dn * dn
            psi = np.fft.ifft(np.fft.ifftshift(spin_k, axes=1) if False else spin_k, axis=1)
            dens = np.abs(psi[0]) ** 2 + np.abs(psi[1]) ** 2
            xx = np.fft.fftshift(dens)
            xm.append(np.sum(np.fft.fftshift(np.fft.fftfreq(N, 1 / L)) * 0 + 0) if False else float(np.sum(_x_of(N, L) * dens) / np.sum(dens)))
        xm = np.array(xm)
        Om = 2 * Ep
        A = np.vstack([np.ones_like(ts), ts, np.cos(Om * ts), np.sin(Om * ts)]).T
        coef = np.linalg.lstsq(A, xm, rcond=None)[0]
        amp = np.hypot(coef[2], coef[3])
        spec_t = np.linspace(0, 6 * np.pi / Ep, 1201)
        resid = xm - coef[0] - coef[1] * ts
        f = np.fft.rfftfreq(len(ts), ts[1] - ts[0]) * 2 * np.pi
        Omm = f[np.argmax(np.abs(np.fft.rfft(resid * np.hanning(len(ts))))[1:]) + 1]
        drift = coef[1] / np.cos(2 * th)
        tremb = amp * Om / np.sin(2 * th)
        print(f"{p:4.1f}   {drift:+.4f}           {p / Ep:.4f}     {tremb:.4f}                     {1 / Ep:.4f}     {drift ** 2 + tremb ** 2:.4f}                       "
              f"{Omm / Om:.3f}            {amp / (np.sin(2 * th) / (2 * Ep * Ep)):.4f}", flush=True)


def _x_of(N, L):
    return np.fft.fftfreq(N, 1.0) * L * 0 + ((np.arange(N) + N // 2) % N - N // 2) * (L / N)


def dirac_budget():
    """Connections: (a) the Dirac 1s energy from our own solver against sqrt(1 - (Z alpha)^2) = 1/gamma at the
    Bohr speed Z alpha c: the orbit takes its share of c, the rest is left for the inner clock, and at
    Z alpha = 1 the orbit takes it all; (b) muonic lead, where the 1s orbit of a point nucleus would lie
    inside the real nucleus (radius taken as 1.2 A^(1/3) fm = 7.1 fm, from memory): the binding falls
    far short and the effective orbit speed stays well below Z alpha c."""
    global X0
    from scipy.optimize import brentq as _bq
    def ground(za):
        def rhs(xx, y, w):
            V, _ = pot(xx)
            return [(1 / xx) * y[0] + (1 + 0.5 * za ** 2 * (w - V)) * y[1], -(1 / xx) * y[1] - 2 * (w - V) * y[0]]
        s = 1e-6
        end = (35.0, lambda w: [1e-12, -1e-12 * (np.sqrt(max(-2 * w, 1e-6)) + 1 / 35.0)])
        g = lambda w: _match(rhs, [s, 0.0], end, 1.0, w)
        ws = np.linspace(-1.2, -0.02, 119)
        vals = [g(w) for w in ws]
        for j in range(len(ws) - 1):
            if np.sign(vals[j]) != np.sign(vals[j + 1]):
                return _bq(g, ws[j], ws[j + 1], xtol=1e-13)
        return np.nan
    print("Z alpha   E / mc^2 (our solver)   sqrt(1 - (Z alpha)^2) = 1/gamma at the Bohr speed   Z for an electron")
    for za in (0.1, 0.3, 0.5, 0.7, 0.9, 0.95):
        w = ground(za)
        print(f"{za:5.2f}     {1 + za * za * w:.6f}                {np.sqrt(1 - za * za):.6f}                                           {za * 137.036:5.1f}", flush=True)
    za = 82 / 137.036
    R_compton = 1.2 * 208 ** (1 / 3) / 1.8676                          # muon reduced Compton wavelength 1.8676 fm (hbar c / m_mu c^2)
    w_point = ground(za)
    old = X0
    X0 = R_compton * za
    w_fin = ground(za)
    X0 = old
    for label, w in (("point nucleus", w_point), ("nucleus of 7.1 fm", w_fin)):
        Erel = 1 + za * za * w
        print(f"muonic lead ({label}): binding {(1 - Erel) * 105.658:.2f} MeV, E/mc^2 = {Erel:.4f}, effective orbit speed sqrt(1 - (E/mc^2)^2) = {np.sqrt(1 - Erel ** 2):.3f} c (Z alpha = {za:.3f})", flush=True)
    print(f"1s radius of a point nucleus: {1.8676 / za:.2f} fm, inside the 7.1 fm nucleus")
    print("scales: zitter amplitude hbar / 2 m_e c = 0.193 pm; muonic hydrogen orbit hbar / (mu c alpha) = 0.285 pm; ratio 2 m_e / (mu alpha) = "
          f"{2 * 137.036 / 185.84:.3f}; the near equality is m_mu / m_e = 206.77 against 3 / (2 alpha) = {1.5 * 137.036:.2f} (0.6 %, numerology)")
    print("critical field (H39) times e times hbar / m c: e E_c hbar / (m c) = m c^2 exactly, the pair energy over the zitter length")


# Masses in MeV from the Particle Data Group's machine-readable table, 2024 edition
# (https://pdg.lbl.gov/2024/mcdata/mass_width_2024.txt, fetched 2026-11-29); the electron and alpha from scipy (CODATA).
PDG_MEV = {"mu": 105.6583755, "tau": 1776.93, "pi+-": 139.57039, "pi0": 134.9768, "K+-": 493.677, "K0": 497.611, "eta": 547.862,
           "p": 938.27208816, "n": 939.5654205, "Lambda": 1115.683, "Sigma+": 1189.37, "Sigma0": 1192.642, "Sigma-": 1197.449,
           "Xi0": 1314.86, "Xi-": 1321.71, "Omega-": 1672.45, "W": 80369.0, "Z": 91188.0, "H": 125200.0}
PDG_TAU_ERR = 0.09


def mass_numerology():
    """Is m_mu / m_e = 3 / (2 alpha) (0.6 % off) more than chance? (a) the known near-misses of this kind;
    (b) how much of the number line simple formulas (a/b) alpha^n pi^k cover at a given tolerance: the
    chance that a random ratio is matched that well; (c) Nambu's rule that masses come in half-units of
    m_e / alpha = 70 MeV, tested on a fixed list against chance; (d) Koide's relation for the three charged
    leptons; (e) the length hbar / mc for particles of different mass, with what it sets."""
    from scipy import constants as C
    from math import gcd
    al = C.fine_structure
    me = C.physical_constants["electron mass energy equivalent in MeV"][0]
    hbarc = C.physical_constants["reduced Planck constant times c in MeV fm"][0]
    m = dict(PDG_MEV); m["e"] = me
    print("(a) near-misses:")
    for name, val, label in (("mu", 1.5 / al, "3 / (2 alpha)"), ("pi+-", 2 / al, "2 / alpha"), ("p", 6 * np.pi ** 5, "6 pi^5")):
        r = m[name] / me
        print(f"    m_{name} / m_e = {r:.4f}   {label} = {val:.4f}   apart by {100 * (r / val - 1):+.4f} %")
    print("(b) share of all ratios between 10 and 10^4 that some formula matches within the tolerance:")
    fams = {"(a/b) / alpha, a, b <= 4": [a / b / al for a in range(1, 5) for b in range(1, 5) if gcd(a, b) == 1],
            "(a/b) alpha^n pi^k, a, b <= 9, n -2..2, k -2..5": [a / b * al ** n * np.pi ** k for a in range(1, 10) for b in range(1, 10)
                                                                 if gcd(a, b) == 1 for n in range(-2, 3) for k in range(-2, 6)]}
    for label, vals in fams.items():
        v = np.sort(np.log([x for x in vals if 10 <= x <= 1e4]))
        row = []
        for tol in (6e-3, 3.4e-3, 2e-5):
            lo, hi = v - tol, v + tol
            cover, end = 0.0, -np.inf
            for a_, b_ in zip(lo, hi):
                cover += max(0.0, b_ - max(a_, end)); end = max(end, b_)
            row.append(cover / (np.log(1e4) - np.log(10)))
        print(f"    {label}: {len(v)} formulas in range; covered at 0.6 %, 0.34 %, 0.002 %: " + ", ".join(f"{x:.4f}" for x in row))
    print("(c) masses in units of m_e / alpha = %.3f MeV, distance to the nearest half-unit (chance: mean 0.125):" % (me / al))
    names = ["mu", "pi+-", "pi0", "K+-", "K0", "eta", "p", "n", "Lambda", "Sigma+", "Sigma0", "Sigma-", "Xi0", "Xi-", "Omega-", "tau"]
    xs = np.array([m[k] * al / me for k in names])
    d = np.abs(xs * 2 - np.round(xs * 2)) / 2
    print("    " + "  ".join(f"{k} {x:.2f}" for k, x in zip(names, xs)))
    rng = np.random.default_rng(1)
    sim = rng.uniform(0, 0.25, size=(200000, len(names))).mean(1)
    print(f"    mean distance {d.mean():.4f}; a random list of {len(names)} is this close or closer {np.mean(sim <= d.mean()):.3f} of the time; "
          f"the four lightest alone (mu, pi+-, pi0, K+-): {d[:4].mean():.4f}")
    sq = lambda a_, b_, c_: (a_ + b_ + c_) / (np.sqrt(a_) + np.sqrt(b_) + np.sqrt(c_)) ** 2
    Q = sq(me, m["mu"], m["tau"])
    dQ = abs(sq(me, m["mu"], m["tau"] + PDG_TAU_ERR) - Q)
    from scipy.optimize import brentq as _bq
    tau_pred = _bq(lambda t: sq(me, m["mu"], t) - 2 / 3, 1500, 2000)
    print(f"(d) Koide: (m_e + m_mu + m_tau) / (sqrt m_e + sqrt m_mu + sqrt m_tau)^2 = {Q:.7f} +- {dQ:.7f}; 2/3 = {2 / 3:.7f}; "
          f"apart by {(Q - 2 / 3) / dQ:+.2f} errors")
    print(f"    the tau mass that makes it exactly 2/3: {tau_pred:.3f} MeV; measured {m['tau']:.2f} +- {PDG_TAU_ERR}")
    print(f"    the same with other triples: (mu, pi+-, p) {sq(m['mu'], m['pi+-'], m['p']):.4f}, (pi+-, K+-, p) {sq(m['pi+-'], m['K+-'], m['p']):.4f}, "
          f"(p, Lambda, Omega-) {sq(m['p'], m['Lambda'], m['Omega-']):.4f} (the value lies between 1/3 and 1)")
    Ec = C.m_e ** 2 * C.c ** 3 / (C.e * C.hbar)
    rp = C.physical_constants["proton rms charge radius"][0] * 1e15
    print("(e) particle   hbar/mc (fm)   trembling 2mc^2/h (Hz)   critical field (V/m)")
    for k in ("e", "mu", "pi+-", "p", "W"):
        print(f"    {k:5s}      {hbarc / m[k]:10.5f}     {2 * m[k] * 1e6 * C.e / C.h:.3e}                {Ec * (m[k] / me) ** 2:.2e}")
    from scipy.special import spherical_jn
    xb = _bq(lambda z: spherical_jn(0, z) - spherical_jn(1, z), 1.0, 3.0)
    print(f"    proton: measured charge radius {rp:.4f} fm = {rp / (hbarc / m['p']):.2f} of its own hbar/mc: it is larger than its length, so it has parts")
    print(f"    three massless particles shut in a sphere of that radius (lowest state x = {xb:.4f}, E = x hbar c / R each): "
          f"{3 * xb * hbarc / rp:.0f} MeV against {m['p']:.0f}; radius that gives the proton mass: {3 * xb * hbarc / m['p']:.3f} fm")


def chirality():
    """H47: every spin-1/2 particle moves at c; its mass is the rate at which it is turned around. The Dirac
    equation in one dimension in the basis of right-movers and left-movers (each at speed c): H = sigma_z k
    + sigma_x m. The mass is the only thing joining the two. Predictions: (a) a particle of momentum p and
    positive energy is, at any moment, a right-mover with probability (1 + v)/2 and a left-mover with
    (1 - v)/2, v = p/E: its speed is the excess of forward over backward; (b) a right-mover at rest is
    turned into a left-mover and back as sin^2(m t): twice the mass, twice the rate; without mass, never."""
    N, L = 2 ** 14, 2000.0
    k = 2 * np.pi * np.fft.fftfreq(N, L / N)
    xg = _x_of(N, L)
    sx = 40.0
    print("(a) mass 1:  p      right minus left   drift of the packet   v = p/E")
    mm = 1.0
    E = np.sqrt(k * k + mm * mm)
    for p in (0.0, 0.5, 1.0, 2.0, 5.0):
        env = np.exp(-0.5 * ((k - p) * sx) ** 2)
        spin = np.array([E + k, mm * np.ones_like(k)]) / np.sqrt((E + k) ** 2 + mm * mm) * env
        cen = []
        for t in (0.0, 20.0):
            psi = np.fft.ifft(spin * np.exp(-1j * E * t), axis=1)
            dens = np.abs(psi[0]) ** 2 + np.abs(psi[1]) ** 2
            cen.append(np.sum(xg * dens) / dens.sum())
        pr = np.sum(np.abs(spin[0]) ** 2) / np.sum(np.abs(spin) ** 2)
        print(f"             {p:3.1f}    {2 * pr - 1:.4f}             {(cen[1] - cen[0]) / 20:.4f}                {p / np.sqrt(p * p + 1):.4f}", flush=True)
    print("(b) a right-mover at rest: share turned into a left-mover")
    env = np.exp(-0.5 * (k * sx) ** 2)
    ts = np.linspace(0, 8, 1601)
    for mm in (0.0, 0.5, 1.0, 2.0):
        E = np.sqrt(k * k + mm * mm) + 1e-300
        w = env ** 2 / np.sum(env ** 2)
        pl = np.array([np.sum(w * (mm / E) ** 2 * np.sin(E * t) ** 2) for t in ts])
        if mm == 0:
            print(f"    mass 0: largest share {pl.max():.4f} (never turned)")
            continue
        j = np.argmax(pl > 0.99 * pl.max())
        first = ts[np.argmax(pl[:int(1.2 * np.pi / (2 * mm) / (ts[1] - ts[0])) + 2])]
        print(f"    mass {mm}: fully turned (share {pl.max():.4f}) first at t = {first:.3f}; predicted pi / 2m = {np.pi / (2 * mm):.3f}", flush=True)


def yukawa():
    """H48: the range of a force is hbar / mc of the particle that carries it. In the plasma of H38 the field
    has mass wp; a slow source (omega = 0.2, nearly static) at the surface makes a field that dies away
    inside as exp(-x sqrt(wp^2 - omega^2)), range ~ 1 / wp: twice the mass, half the range. With the pion's
    mass this length is 1.41 fm, the range of the force between nucleons; with the W's, 0.0025 fm."""
    print("mass wp   decay per unit length measured   sqrt(wp^2 - omega^2)   range 1 / decay")
    for wp, fit in ((0.5, (10.3, 14.0)), (1.0, (10.2, 12.5)), (2.0, (10.1, 11.5))):
        _, a, _ = light_in_matter(0.2, w0=0.0, wp=wp, gamma=0.002, fit=fit)
        print(f"{wp:4.1f}      {a:.4f}                            {np.sqrt(wp * wp - 0.04):.4f}                 {1 / a:.3f}", flush=True)


def energy_shares(omega, w0, wp=1.0, gamma=0.002, dx=0.02, L=70.0, region=(14, 30)):
    """The steady wave of H30 / H38, with the time-averaged energy per length in its four places between
    x = 14 and 30: electric E^2/2, magnetic H^2/2, the electrons' motion J^2 / 2 wp^2 and the springs
    w0^2 P^2 / 2 wp^2 (their sum changes by J E, the work of the field), and the energy flow E H.
    Returns (u_E, u_B, u_kin, u_spring, flow)."""
    dt = 0.5 * dx
    x = dx * np.arange(int(L / dx))
    med = (x >= 10.0).astype(float)
    sig = np.where(x > L - 15, 3.0 * ((x - (L - 15)) / 15) ** 3, 0.0)
    sig[x < 3] = 3.0 * ((3 - x[x < 3]) / 3) ** 3
    E = np.zeros_like(x); H = np.zeros(len(x) - 1); P = np.zeros_like(x); J = np.zeros_like(x)
    period = 2 * np.pi / omega
    steps = int((150.0 + 40 * period) / dt)
    start = steps - int(round(20 * period / dt))
    sel = (x > region[0]) & (x < region[1])
    acc = np.zeros(5)
    src = int(6.0 / dx)
    for s in range(steps):
        t = s * dt
        H_old = H.copy()
        H -= dt / dx * (E[1:] - E[:-1]) + dt * 0.5 * (sig[1:] + sig[:-1]) * H
        J_old = J.copy()
        J += dt * med * (-w0 * w0 * P - gamma * J + wp * wp * E)
        P += dt * J
        if s >= start:                                              # E at t; H and J centred on t
            Hc = 0.25 * (H[1:] + H[:-1] + H_old[1:] + H_old[:-1])
            Jc = 0.5 * (J + J_old)
            Pc = P - 0.5 * dt * J
            Ei = E[1:-1]
            m = sel[1:-1]
            acc += [np.mean(Ei[m] ** 2) / 2, np.mean(Hc[m] ** 2) / 2, np.mean(Jc[1:-1][m] ** 2) / (2 * wp * wp),
                    w0 * w0 * np.mean(Pc[1:-1][m] ** 2) / (2 * wp * wp), np.mean(Ei[m] * Hc[m])]
        E[1:-1] -= dt / dx * (H[1:] - H[:-1]) + dt * J[1:-1] + dt * sig[1:-1] * E[1:-1]
        E[src] += dt * np.sin(omega * t) * min(t / (10 * period), 1.0)
    return acc / (steps - start)


def parked_energy():
    """H49: where the missing speed is. (a) Light with mass (the plasma of H38, mass wp = 1): half the
    energy is electric; the other half is shared between the magnetic field, v^2 / 2, and the electrons'
    motion, 1 / (2 gamma^2), with v = k / omega and 1 / gamma = wp / omega: the triangle v^2 + 1/gamma^2 = 1
    is the split of the energy between what travels and what vibrates on the spot. (b) Light in the
    medium of springs (H30): the pulse speed of H33 is the energy flow divided by all the energy,
    the part in the vibrating electrons included: the light is slow because its energy is parked there."""
    print("(a) plasma:  omega   electric   magnetic   v^2/2     electrons   1/(2 gamma^2)   flow / energy   v = k/omega")
    for w in (1.1, 1.3, 2.0, 3.0):
        uE, uB, uK, uS, S = energy_shares(w, 0.0)
        tot = uE + uB + uK
        v2 = 1 - 1 / (w * w)
        print(f"             {w:.1f}     {uE / tot:.4f}     {uB / tot:.4f}     {v2 / 2:.4f}    {uK / tot:.4f}      {1 / (2 * w * w):.4f}          {S / tot:.4f}          {np.sqrt(v2):.4f}", flush=True)
    print("(b) springs: omega   in the field   in the electrons (motion + springs)   flow / energy   pulse speed 1/n_g (H33)   c/n")
    for w in (1.0, 1.5, 1.8):
        uE, uB, uK, uS, S = energy_shares(w, 2.0)
        tot = uE + uB + uK + uS
        f = lambda z: z * np.sqrt(1 + 1 / (4 - z * z - 0.002j * z) + 0j)
        ng = ((f(w + 1e-5) - f(w - 1e-5)) / 2e-5).real
        print(f"             {w:.1f}     {(uE + uB) / tot:.4f}         {(uK + uS) / tot:.4f}                                {S / tot:.4f}          {1 / ng:.4f}                    {1 / _n_lorentz(w):.4f}", flush=True)


def kink():
    """H50: a particle made of nothing but vibration. A chain of pendulums coupled by springs
    (phi_tt = phi_xx - sin phi; waves on the chain move at 1) carries a twist of one full turn, the kink.
    It is pushed by a constant torque F on every pendulum. Newton's mechanics throughout; prediction: the
    kink behaves as a relativistic particle with the chain's wave speed for c: momentum 2 pi F t, rest
    energy M = 8, speed p / sqrt(p^2 + M^2), never reaching 1, and it contracts by 1 / gamma (its steepest
    slope, 2 at rest, becomes 2 gamma)."""
    F, dx = 0.01, 0.04
    x = np.arange(-400, 40, dx)                                  # the torque drives this kink towards -x
    dt = 0.5 * dx
    phi0 = np.arcsin(F)
    phi = 4 * np.arctan(np.exp(x)) + phi0
    vel = np.zeros_like(x)
    def acc(p):
        a = np.zeros_like(p)
        a[1:-1] = (p[2:] - 2 * p[1:-1] + p[:-2]) / dx ** 2
        return a - np.sin(p) + F
    a = acc(phi)
    pos = lambda p: np.interp(np.pi + phi0, p, x)
    print("time    speed measured   p / sqrt(p^2 + M^2)   steepest slope / 2 (gamma)   sqrt(1 + (p/M)^2)   Newton would give")
    t, last_t, last_x = 0.0, 0.0, pos(phi)
    marks = [25, 50, 100, 150, 200, 300, 400]
    for step in range(1, int(marks[-1] / dt) + 2):
        vel += 0.5 * dt * a
        phi += dt * vel
        a = acc(phi)
        vel += 0.5 * dt * a
        t = step * dt
        for mk in marks:
            if abs(t - (mk - 2)) < dt / 2:
                last_t, last_x = t, pos(phi)
            if abs(t - (mk + 2)) < dt / 2:
                v = (pos(phi) - last_x) / (t - last_t)
                p = 2 * np.pi * F * mk
                slope = np.max(np.gradient(phi, dx))
                v = abs(v)
                print(f"{mk:4d}    {v:.4f}           {p / np.sqrt(p * p + 64):.4f}                {slope / 2:.4f}                       {np.sqrt(1 + (p / 8) ** 2):.4f}              {p / 8:.3f}", flush=True)


def pair_creation():
    """H51: three results are one formula. A Dirac particle in one dimension is a right-mover and a
    left-mover joined by the mass (H47): H = sigma_z k + sigma_x m. A constant force F makes k = F t, so
    the two levels +-k cross at the rate 2F with the coupling m: the Landau-Zener crossing of H24. A
    particle thrown against the force is normally turned around by its mass (a ball thrown upward comes
    down); it is NOT turned, and ends with negative energy, with probability exp(-2 pi m^2 / 2F) =
    exp(-pi m^2 / F). With F = eE this is exp(-pi E_c / E), E_c = m^2 c^3 / (e hbar) the critical field of
    H39: the rate at which a field tears pairs out of the vacuum (Schwinger). Only m^2 / F matters.
    (b) The same in the crystal of H43 (Zener breakdown): a chain with alternating bonds t1, t2 has two
    bands with the gap D = 2 |t1 - t2|; pushed by F through one Bloch period the electron crosses the gap
    once and jumps it with exp(-pi D^2 / (4 sqrt(t1 t2) F))."""
    from scipy.integrate import solve_ivp
    from scipy.linalg import solve_banded
    print("(a) mass   force   m^2 / F   not turned (ends with negative energy)   exp(-pi m^2 / F)")
    for mm, F in ((1.0, 0.5), (1.0, 1.0), (1.0, 2.0), (1.0, 5.0), (2.0, 4.0), (0.5, 0.25), (0.5, 1.25)):
        T = 150.0 * mm / F
        def rhs(t, y):
            return -1j * np.array([F * t * y[0] + mm * y[1], mm * y[0] - F * t * y[1]])
        state = lambda k, sign: np.linalg.eigh(np.array([[k, mm], [mm, -k]]))[1][:, 1 if sign > 0 else 0]
        sol = solve_ivp(rhs, (-T, T), state(-F * T, +1).astype(complex), method="DOP853", rtol=1e-10, atol=1e-12)
        p = abs(state(F * T, -1) @ sol.y[:, -1]) ** 2              # started with positive energy, ends with negative
        print(f"    {mm:.1f}    {F:5.2f}   {mm * mm / F:5.2f}     {p:.4f}                                    {np.exp(-np.pi * mm * mm / F):.4f}", flush=True)
    t1, t2 = 1.0, 0.8
    gap, vel = 2 * abs(t1 - t2), np.sqrt(t1 * t2)
    cells = 800
    n = 2 * cells
    xs = 0.5 * np.arange(n) - cells / 2                           # A sites at whole numbers, B sites half a cell on
    hop = -np.where(np.arange(n - 1) % 2 == 0, t1, t2)
    H0 = np.diag(hop, 1) + np.diag(hop, -1)
    H0[0, -1] = H0[-1, 0] = -t2
    w, U = np.linalg.eigh(H0)
    lower = U[:, w < 0]
    print(f"(b) chain with bonds {t1}, {t2}: gap {gap:.2f}, bands {abs(t1 - t2):.1f} to {t1 + t2:.1f} either side of zero")
    print("    force   share in the upper band before   after one Bloch period   exp(-pi D^2 / (4 sqrt(t1 t2) F))")
    for F in (0.025, 0.05, 0.1, 0.2):
        psi = np.exp(-0.5 * (xs / 30.0) ** 2).astype(complex)
        psi /= np.linalg.norm(psi)
        before = 1 - np.linalg.norm(lower.T @ psi) ** 2
        dt = 0.01
        V = -F * xs
        ab = np.zeros((3, n), complex)
        ab[0, 1:] = 0.5j * dt * hop; ab[1] = 1 + 0.5j * dt * V; ab[2, :-1] = 0.5j * dt * hop
        steps = int(round(2 * np.pi / F / dt))
        dt_last = 2 * np.pi / F - (steps - 1) * dt                # the final step lands on the period exactly
        for s in range(steps):
            if s == steps - 1:
                d_ = dt_last
                ab[0, 1:] = 0.5j * d_ * hop; ab[1] = 1 + 0.5j * d_ * V; ab[2, :-1] = 0.5j * d_ * hop
            else:
                d_ = dt
            r = (1 - 0.5j * d_ * V) * psi
            r[:-1] -= 0.5j * d_ * hop * psi[1:]
            r[1:] -= 0.5j * d_ * hop * psi[:-1]
            psi = solve_banded((1, 1), ab, r)
        after = 1 - np.linalg.norm(lower.T @ psi) ** 2
        print(f"    {F:5.3f}   {before:.5f}                          {after:.4f}                    {np.exp(-np.pi * gap ** 2 / (4 * vel * F)):.4f}", flush=True)


def wave_virial():
    """H52: the equal sharing of H49 for any steady wave of light in matter. Counting the electric field
    and the springs as 'potential' and the magnetic field and the electrons' motion as 'kinetic', a
    travelling wave has as much of the one as of the other: electric + springs = magnetic + motion. The
    plasma of H49 (no springs, half the energy electric) is the special case. Where no wave travels (the
    stop band) the field is in step everywhere and the rule changes: motion = electric + springs +
    magnetic."""
    print("medium      omega   electric   springs   magnetic   motion    electric + springs   magnetic + motion")
    for label, w, w0, region in (("springs", 1.0, 2.0, (14, 30)), ("springs", 1.5, 2.0, (14, 30)), ("springs", 1.8, 2.0, (14, 30)),
                                 ("springs", 2.5, 2.0, (14, 30)), ("plasma", 1.3, 0.0, (14, 30)), ("plasma", 3.0, 0.0, (14, 30))):
        uE, uB, uK, uS, S = energy_shares(w, w0, region=region)
        tot = uE + uB + uK + uS
        print(f"{label:8s}    {w:.1f}     {uE / tot:.4f}     {uS / tot:.4f}    {uB / tot:.4f}     {uK / tot:.4f}    {(uE + uS) / tot:.4f}               {(uB + uK) / tot:.4f}", flush=True)
    print("no wave travels (shares measured in the first 1.5 lengths inside the surface):")
    print("medium      omega   electric   springs   magnetic   motion    electric + springs + magnetic   motion")
    for label, w, w0 in (("springs", 2.1, 2.0), ("plasma", 0.6, 0.0)):
        uE, uB, uK, uS, S = energy_shares(w, w0, region=(10.1, 11.5))
        tot = uE + uB + uK + uS
        print(f"{label:8s}    {w:.1f}     {uE / tot:.4f}     {uS / tot:.4f}    {uB / tot:.4f}     {uK / tot:.4f}    {(uE + uS + uB) / tot:.4f}                          {uK / tot:.4f}", flush=True)


# Charge radii in fm from the Particle Data Group's API (https://pdgapi.lbl.gov/summaries/S008, S010, S016, S017, S020;
# fetched 2026-11-29), and the proton's radius in earlier CODATA sets (https://physics.nist.gov/cuu/Constants/ArchiveASCII/).
PDG_RADII = {"pi+-": (0.6590, 0.0038), "K+-": (0.560, 0.031), "p": (0.84075, 0.00064), "p (magnetic)": (0.851, 0.026),
             "n (magnetic)": (0.8641, 0.0086), "Sigma-": (0.78, 0.10)}
CODATA_RP = {2006: (0.8768, 0.0069), 2010: (0.8775, 0.0051), 2014: (0.8751, 0.0061), 2018: (0.8414, 0.0019), 2022: (0.84075, 0.00064)}


def _pdg_table():
    """The PDG 2024 table of masses and widths (data/pdg_mass_width_2024.txt, from
    https://pdg.lbl.gov/2024/mcdata/mass_width_2024.txt): rows (ids, mass MeV, error MeV, width MeV or None, name)."""
    import os
    rows = []
    for line in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "pdg_mass_width_2024.txt")):
        if line.startswith("*") or not line[33:51].strip():
            continue
        w = line[70:88].strip()
        rows.append(([int(v) for v in line[:32].split()], 1000 * float(line[33:51]), 1000 * float(line[52:60]),
                     1000 * float(w) if w else None, " ".join(line[107:].split())))
    return rows


def _koide_q(a, b, c):
    return (a + b + c) / (np.sqrt(a) + np.sqrt(b) + np.sqrt(c)) ** 2


def _koide_masses(th):
    return np.sort(1 + np.sqrt(2) * np.cos(th + 2 * np.pi * np.arange(3) / 3)) ** 2


def koide():
    """Koide's relation, second round. (a) Written as sqrt(m_i) = M (1 + sqrt 2 cos(theta + 2 pi i / 3)) the
    relation holds for any angle (Lean koide_from_angle), so the three lepton masses are one scale M and
    one angle. What is the angle? (b) What theta = 2/9 exactly would predict. (c) How much of the allowed
    range of theta simple fractions cover at that closeness. (d) The same quantity for triples of quarks
    (PDG 2024 masses; quark masses depend on the definition and the scale they are quoted at). (e) Does
    2/3 survive when the masses are carried to one common energy scale (QED running, one loop:
    m(mu) = m [1 - (alpha/pi)(1 + (3/4) ln(mu^2/m^2))], a formula we had from memory; the literature,
    arXiv:hep-ph/0602134, says the relation fails for running masses by about 0.2 % at the Z mass)."""
    from scipy import constants as C
    pc = C.physical_constants
    me = pc["electron mass energy equivalent in MeV"][0]
    rme, drme = pc["muon-electron mass ratio"][0], pc["muon-electron mass ratio"][2]
    tab = {r[4].split()[0]: r for r in _pdg_table() if r[0][0] < 100}
    mu, tau, dtau = tab["mu"][1], tab["tau"][1], tab["tau"][2]
    Q = _koide_q(me, mu, tau)
    dQ = abs(_koide_q(me, mu, tau + dtau) - Q)
    print(f"(a) leptons: Q = {Q:.7f} +- {dQ:.7f}; 2/3 is {(Q - 2 / 3) / dQ:+.2f} errors away")
    f1 = lambda t, r: _koide_masses(t)[1] / _koide_masses(t)[0] - r
    f2 = lambda t, r: _koide_masses(t)[2] / _koide_masses(t)[1] - r
    th1 = brentq(f1, 0.15, 0.26, args=(rme,), xtol=1e-15)
    dth1 = abs(brentq(f1, 0.15, 0.26, args=(rme + drme,), xtol=1e-15) - th1)
    th2 = brentq(f2, 0.15, 0.26, args=(tau / mu,), xtol=1e-15)
    dth2 = abs(brentq(f2, 0.15, 0.26, args=((tau + dtau) / mu,), xtol=1e-15) - th2)
    print(f"    the angle from m_mu / m_e alone:  {th1:.10f} +- {dth1:.1e}")
    print(f"    the angle from m_tau / m_mu alone: {th2:.7f} +- {dth2:.1e}   (the two agree: that is Koide's relation)")
    print(f"    2/9 = {2 / 9:.10f}: {abs(th1 - 2 / 9) / (2 / 9):.2e} of itself from the first, {(th1 - 2 / 9) / dth1:+.0f} of its errors; {(th2 - 2 / 9) / dth2:+.2f} errors from the second")
    m = _koide_masses(2 / 9)
    print(f"(b) theta = 2/9 exactly predicts m_mu / m_e = {m[1] / m[0]:.5f} (measured {rme:.7f}: {m[1] / m[0] / rme - 1:+.2e}, {(m[1] / m[0] - rme) / drme:+.0f} errors)")
    print(f"    and m_tau = {mu * m[2] / m[1]:.3f} MeV (measured {tau:.2f} +- {dtau:.2f}: {(mu * m[2] / m[1] - tau) / dtau:+.2f} errors)")
    eps = 1e-7
    sens = (np.log(_koide_masses(th1 * (1 + eps))[1] / _koide_masses(th1 * (1 + eps))[0]) - np.log(rme)) / eps
    print(f"    (the electron sits near the zero of the cosine: a change of theta by one part moves m_mu / m_e by {sens:.1f} parts)")
    top = np.pi / 12
    tol = abs(th1 - 2 / 9)
    from math import gcd
    fams = {"a/b, b <= 9": [a / b for b in range(1, 10) for a in range(1, b) if gcd(a, b) == 1],
            "a/b and pi a/b, b <= 30": [a / b * k for b in range(1, 31) for a in range(1, b) if gcd(a, b) == 1 for k in (1, np.pi)]}
    print(f"(c) theta must lie between 0 and pi/12 = {top:.4f} (all three roots positive); share of that range within {tol:.1e} of a formula:")
    for label, vals in fams.items():
        v = np.unique([x for x in vals if 0 < x < top])
        print(f"    {label}: {len(v)} formulas in range, covering {2 * tol * len(v) / top:.1e}")
    rng = np.random.default_rng(7)
    print("(d) quarks (PDG 2024):  triple        Q +- error")
    q = {k: tab[k] for k in "udscbt"}
    for tr in ("uds", "dsb", "uct", "scb", "cbt"):
        s_ = np.array([rng.normal(q[k][1], q[k][2], 20000) for k in tr])
        vals = _koide_q(*s_)
        print(f"                        {', '.join(tr)}       {_koide_q(*[q[k][1] for k in tr]):.4f} +- {vals.std():.4f}")
    print("(e) the lepton masses carried to one scale (one-loop QED):  scale (MeV)   Q          Q / (2/3) - 1")
    al = C.fine_structure
    for scale in (mu, tau, 1e3, tab["Z"][1], 1e16 * 1e3):
        run = [mm * (1 - al / np.pi * (1 + 0.75 * np.log(scale ** 2 / mm ** 2))) for mm in (me, mu, tau)]
        Qr = _koide_q(*run)
        print(f"                                                                {scale:10.4g}    {Qr:.6f}   {Qr / (2 / 3) - 1:+.2e}")


def proton_radius():
    """The proton's charge radius is 4.00 of its own hbar / m c (found in the mass numerology). (a) Through
    the history of the measurement. (b) The same ratio for other particles whose radius is measured.
    (c) The chance of such a hit. (d) What the simplest model of massless parts in a sphere gives. Radii
    from the PDG (API) and CODATA archives, fetched; masses from the PDG table."""
    from scipy import constants as C
    from scipy.special import spherical_jn
    from scipy.integrate import quad
    hbarc = C.physical_constants["reduced Planck constant times c in MeV fm"][0]
    tab = {r[4]: r for r in _pdg_table()}
    mass = {"pi+-": tab["pi +"][1], "K+-": tab["K +"][1], "p": tab["p +"][1], "p (magnetic)": tab["p +"][1],
            "n (magnetic)": tab["n 0"][1], "Sigma-": tab["Sigma -"][1]}
    lam = hbarc / mass["p"]
    print(f"(a) the proton's hbar / m c = {lam:.6f} fm; a radius of exactly 4 of them would be {4 * lam:.5f} fm")
    print("    CODATA set   radius (fm)        radius / (hbar / m c)   errors from 4")
    for year, (r, dr) in CODATA_RP.items():
        print(f"    {year}         {r:.5f} +- {dr:.5f}   {r / lam:.4f} +- {dr / lam:.4f}        {(r / lam - 4) / (dr / lam):+.1f}")
    print("(b) particle        radius (fm)        hbar / m c (fm)   ratio")
    for k, (r, dr) in PDG_RADII.items():
        l_ = hbarc / mass[k]
        print(f"    {k:14s}  {r:.4f} +- {dr:.4f}   {l_:.4f}            {r / l_:.3f} +- {dr / l_:.3f}")
    r, dr = CODATA_RP[2022]
    d = abs(r / lam - 4)
    print(f"(c) the ratio is {d:.4f} from a whole number; a random ratio is that close to a whole number {2 * d:.4f} of the time, "
          f"to a whole or half number {4 * d:.4f}; with six radii in the table and two kinds of radius, a few times that")
    x = brentq(lambda z: spherical_jn(0, z) - spherical_jn(1, z), 1, 3)
    f = lambda rr, p: (spherical_jn(0, x * rr) ** 2 + spherical_jn(1, x * rr) ** 2) * rr ** (2 + p)
    rms = np.sqrt(quad(f, 0, 1, args=(2,))[0] / quad(f, 0, 1, args=(0,))[0])
    print(f"(d) massless particles in a sphere of radius R (lowest state x = {x:.4f}): the charge's rms radius is {rms:.4f} R; "
          f"mass x radius / hbar c = {3 * x * rms:.3f} from the three energies alone, {4 * x * rms:.3f} with the energy of the "
          f"pressure that holds them in (4/3 of the first); measured {r / lam:.4f}")


def nambu_all():
    """Nambu's half-units outside the hand-picked list. The rule is frozen from the first round: unit
    m_e / alpha = 70.025 MeV, distance of mass / unit to the nearest half. Samples fixed before looking:
    A: every hadron in the PDG 2024 table below 2000 MeV with a width under 10 MeV (a wider one has no mass
    to a quarter unit), equal masses counted once; B: the same with partners within 10 MeV of each other
    merged into their mean; C: every hadron below 2000 MeV. Chance: mean distance 0.125. Then the same
    for every unit between 40 and 120 MeV: is 70 special?"""
    from scipy import constants as C
    unit = C.physical_constants["electron mass energy equivalent in MeV"][0] / C.fine_structure
    rows = [r for r in _pdg_table() if r[0][0] >= 100 and 0 < r[1] < 2000]
    def uniq(ms):
        return np.unique(np.round(ms, 6))
    A = uniq([r[1] for r in rows if r[3] is not None and r[3] < 10])
    groups, cur = [], [A[0]]
    for v in A[1:]:
        if v - cur[-1] < 10:
            cur.append(v)
        else:
            groups.append(np.mean(cur)); cur = [v]
    groups.append(np.mean(cur))
    B = np.array(groups)
    Cc = uniq([r[1] for r in rows])
    byname = {}
    for r in rows:                                                # added after the first look: C with charge partners
        byname.setdefault(r[4].rsplit(" ", 1)[0], []).append(r[1])  # (same name) counted once, since they are not independent
    D = np.array(sorted(np.mean(v) for v in byname.values()))
    err = {}
    for r in rows:
        err.setdefault(r[4].rsplit(" ", 1)[0], []).append(r[2])
    Derr = np.array([max(err[k]) for k in sorted(byname, key=lambda k: np.mean(byname[k]))])
    dist = lambda ms, u: np.abs(2 * ms / u - np.round(2 * ms / u)) / 2
    rng = np.random.default_rng(3)
    print(f"unit {unit:.3f} MeV")
    for label, ms in (("A narrow hadrons", A), ("B merged partners", B), ("C all hadrons", Cc), ("D = C, one per name", D)):
        d = dist(ms, unit).mean()
        sim = rng.uniform(0, 0.25, size=(100000, len(ms))).mean(1)
        print(f"{label:18s}: {len(ms):3d} masses, mean distance {d:.4f} (chance 0.125); a random list does as well {np.mean(sim <= d):.3f} of the time")
    print("B in units: " + "  ".join(f"{v / unit:.2f}" for v in B))
    print("D split by how well the mass is measured (added after the first look):")
    for label, sel in (("error under 1 MeV", Derr < 1), ("error 1 to 5 MeV", (Derr >= 1) & (Derr < 5)), ("error 5 MeV or more", Derr >= 5)):
        sim = rng.uniform(0, 0.25, size=(100000, sel.sum())).mean(1)
        print(f"    {label:20s}: {sel.sum():3d} masses, mean distance {dist(D[sel], unit).mean():.4f}; a random list does as well {np.mean(sim <= dist(D[sel], unit).mean()):.3f} of the time")
    print(f"    {np.sum(np.abs(D / 10 - np.round(D / 10)) < 1e-6)} of the {len(D)} masses in D are quoted as whole multiples of 10 MeV")
    bad = Derr >= 5
    jit = np.array([dist(D[bad] + rng.normal(0, Derr[bad]), unit).mean() for _ in range(20000)])
    print(f"    the {bad.sum()} poorly measured ones moved within their own errors: mean distance {jit.mean():.4f} +- {jit.std():.4f} "
          f"(as quoted {dist(D[bad], unit).mean():.4f}; as low as quoted {np.mean(jit <= dist(D[bad], unit).mean()):.4f} of the time)")
    res = np.round(D[bad] % 70).astype(int)
    print("    their quoted masses modulo 70 MeV: " + " ".join(str(v) for v in np.sort(res)))
    us = np.arange(40.0, 120.0, 0.05)
    for label, ms in (("A", A), ("B", B), ("C", Cc), ("D", D)):
        ds = np.array([dist(ms, u).mean() for u in us])
        best = us[np.argsort(ds)[:5]]
        print(f"units 40 to 120 MeV, sample {label}: {np.mean(ds <= dist(ms, unit).mean()):.3f} of them do as well as {unit:.2f} or better; the best five: "
              + ", ".join(f"{u:.2f} ({dist(ms, u).mean():.4f})" for u in best))


def dead_or_alive():
    """Every near-miss found so far, taken as an exact relation and held against today's errors."""
    from scipy import constants as C
    pc = C.physical_constants
    me = pc["electron mass energy equivalent in MeV"][0]
    tab = {r[4]: r for r in _pdg_table()}
    hbarc = pc["reduced Planck constant times c in MeV fm"][0]
    ia = pc["inverse fine-structure constant"]
    rows = [("m_p / m_e = 6 pi^5", pc["proton-electron mass ratio"][0], pc["proton-electron mass ratio"][2], 6 * np.pi ** 5),
            ("m_mu / m_e = 3 / (2 alpha)", pc["muon-electron mass ratio"][0], pc["muon-electron mass ratio"][2], 1.5 * ia[0]),
            ("m_pi / m_e = 2 / alpha", tab["pi +"][1] / me, tab["pi +"][2] / me, 2 * ia[0]),
            ("1 / alpha = 4 pi^3 + pi^2 + pi", ia[0], ia[2], 4 * np.pi ** 3 + np.pi ** 2 + np.pi),
            ("m_mu / m_e from theta = 2/9", pc["muon-electron mass ratio"][0], pc["muon-electron mass ratio"][2],
             _koide_masses(2 / 9)[1] / _koide_masses(2 / 9)[0])]
    mu, tau, dtau = tab["mu -"][1], tab["tau -"][1], tab["tau -"][2]
    Q = _koide_q(me, mu, tau)
    rows.append(("Koide's Q = 2/3", Q, abs(_koide_q(me, mu, tau + dtau) - Q), 2 / 3))
    lam = hbarc / tab["p +"][1]
    rows.append(("r_p = 4 hbar / m_p c", CODATA_RP[2022][0] / lam, CODATA_RP[2022][1] / lam, 4.0))
    print("relation                        measured          formula          apart (relative)   in errors    the measurement is good to")
    for label, val, err, form in rows:
        print(f"{label:30s}  {val:<16.10g}  {form:<15.10g}  {val / form - 1:+.2e}          {(val - form) / err:+10.1f}   {err / val:.1e}")


def _breather(x, t, w, v=0.0):
    """The pulsating bound pair of a twist and a counter-twist in the pendulum chain (formula from memory;
    checked in breather_clock by its keeping its energy and period), moving at v."""
    g = 1 / np.sqrt(1 - v * v)
    k = np.sqrt(1 - w * w)
    return 4 * np.arctan(k / w * np.sin(w * g * (t - v * x)) / np.cosh(k * g * (x - v * t)))


def _chain_run(phi, vel, x, T, dx, every=5, window=12.0):
    """The chain of H50 without torque, velocity-Verlet; returns samples of (t, centre of the energy within
    +-window of its peak, phi at that centre, energy and momentum within the window, total energy)."""
    dt = 0.5 * dx
    def acc(p):
        a = np.zeros_like(p)
        a[1:-1] = (p[2:] - 2 * p[1:-1] + p[:-2]) / dx ** 2
        return a - np.sin(p)
    a = acc(phi)
    out = []
    ker = np.ones(int(3.0 / dx)) / int(3.0 / dx)
    for step in range(int(T / dt) + 1):
        if step % every == 0:
            px = np.gradient(phi, dx)
            e = 0.5 * vel ** 2 + 0.5 * px ** 2 + 1 - np.cos(phi)
            c0 = x[np.argmax(np.convolve(e, ker, mode="same"))]
            m = np.abs(x - c0) < window
            c = np.sum(x[m] * e[m]) / np.sum(e[m])
            out.append((step * dt, c, np.interp(c, x, phi), np.sum(e[m]) * dx, -np.sum(vel[m] * px[m]) * dx, np.sum(e) * dx))
        vel += 0.5 * dt * a
        phi += dt * vel
        a = acc(phi)
        vel += 0.5 * dt * a
    return np.array(out)


def _clock_period(t, s):
    z = np.where(np.sign(s[1:]) != np.sign(s[:-1]))[0]
    tz = t[z] - s[z] * (t[z + 1] - t[z]) / (s[z + 1] - s[z])
    return 2 * np.mean(np.diff(tz)), len(tz)


def breather_clock():
    """H53: a clock made of vibration runs slow when it moves. In the pendulum chain of H50 a twist and a
    counter-twist bound together pulsate: a clock with the rest frequency w and the rest energy
    16 sqrt(1 - w^2). Prediction (the chain's wave speed 1 for c): moving at v its period, read at its own
    centre, is gamma times longer, and its energy gamma times larger. (a) Started as the moving solution:
    the chain's Newtonian mechanics has to carry it on. (b) Not circular: a clock at rest is given a
    plain Galilean shove (every pendulum's speed changed by -v times the local slope), sheds some waves
    and settles; then its energy E, momentum P, speed and period are measured. Predictions: speed = P/E;
    with M = sqrt(E^2 - P^2) and the rest frequency w' = sqrt(1 - (M/16)^2) that belongs to it, the period
    is (E/M) 2 pi / w'."""
    w, dx = 0.6, 0.04
    eps = 1e-5
    print(f"(a) rest frequency {w}: rest period {2 * np.pi / w:.4f}, rest energy 16 sqrt(1 - w^2) = {16 * np.sqrt(1 - w * w):.4f}")
    print("    speed   period measured / rest period   gamma     energy on the grid / rest energy   speed measured   energy kept to")
    for v in (0.0, 0.3, 0.6, 0.8):
        g = 1 / np.sqrt(1 - v * v)
        T = 5.2 * g * 2 * np.pi / w
        x = np.arange(-30.0, 30.0 + v * T + dx / 2, dx)
        phi = _breather(x, 0.3, w, v)
        vel = (_breather(x, 0.3 + eps, w, v) - _breather(x, 0.3 - eps, w, v)) / (2 * eps)
        o = _chain_run(phi, vel, x, T, dx)
        per, nz = _clock_period(o[:, 0], o[:, 2])
        vm = np.polyfit(o[:, 0], o[:, 1], 1)[0]
        print(f"    {v:.1f}     {per / (2 * np.pi / w):.4f}                          {g:.4f}    {o[0, 5] / (16 * np.sqrt(1 - w * w)):.4f}                             {vm:.4f}           "
              f"{np.ptp(o[:, 5]) / o[0, 5]:.1e}", flush=True)
    print("(b) a clock at rest, shoved:  shove   energy   momentum   speed measured   P/E      period measured   (E/M) 2 pi / w'   rest clock's period x E/M")
    for v in (0.2, 0.5, 0.8):
        x = np.arange(-150.0, 330.0 + dx / 2, dx)
        phi = _breather(x, 1.0 / w, w)
        vel = (_breather(x, 1.0 / w + eps, w) - _breather(x, 1.0 / w - eps, w)) / (2 * eps) - v * np.gradient(phi, dx)
        o = _chain_run(phi, vel, x, 260.0, dx)
        late = o[:, 0] > 120.0
        E, P = o[late, 3].mean(), o[late, 4].mean()
        vm = np.polyfit(o[late, 0], o[late, 1], 1)[0]
        per, nz = _clock_period(o[late, 0], o[late, 2])
        M = np.sqrt(E * E - P * P)
        w2 = np.sqrt(1 - (M / 16) ** 2)
        print(f"                              {v:.1f}     {E:.4f}  {P:.4f}     {vm:.4f}           {P / E:.4f}   {per:.4f}           {E / M * 2 * np.pi / w2:.4f}            "
              f"{E / M * 2 * np.pi / w:.4f}   (of the start's energy {o[0, 5]:.4f}, {1 - E / o[0, 5]:.3f} was shed; {nz} ticks)", flush=True)


def zeno_leak_fine():
    """H28b again: the sharp check leaked as dt^0.56-0.62 where a step should give dt^0.5. Two suspects:
    the grid rounding the step (then finer grids come closer to 0.5 at the same dt), or the wave
    function's steep rise just left of the cut (it is in the barrier, growing as exp(kappa |x|)), which
    adds a part growing as dt to the sqrt(dt) of the step (then the slope tends to 0.5 as dt -> 0 on any
    grid fine enough, rising as sqrt(dt) grows towards 1/kappa)."""
    b = 1.5
    dts = np.logspace(-5, -1, 9)
    print("slope of log(leak) against log(dt) between neighbouring dt:")
    print("grid h    " + "  ".join(f"{np.sqrt(dts[i] * dts[i + 1]):8.1e}" for i in range(len(dts) - 1)) + "    kappa at the cut")
    for h in (0.02, 0.01, 0.005, 0.0025):
        x = np.arange(-4, 4 + h / 2, h)
        V = (x * x - b * b) ** 2
        Hm = np.diag(1 / h ** 2 + V) + np.diag(np.full(len(x) - 1, -0.5 / h ** 2), 1) + np.diag(np.full(len(x) - 1, -0.5 / h ** 2), -1)
        E, U = np.linalg.eigh(Hm)
        left = (U[:, 0] + U[:, 1]) / np.sqrt(2)
        if np.sum(left[x < 0] ** 2) < 0.5:
            left = (U[:, 0] - U[:, 1]) / np.sqrt(2)
        cut = np.where(x < 0, left, 0.0); cut /= np.linalg.norm(cut)
        i0 = np.argmin(abs(x))
        kappa = np.log(abs(cut[i0 - 1 - int(0.1 / h)] / cut[i0 - 1])) / 0.1
        c = U.T @ cut
        ls = [np.sum(np.abs((U @ (np.exp(-1j * E * dt) * c))[x >= 0]) ** 2) for dt in dts]
        sl = np.diff(np.log(ls)) / np.diff(np.log(dts))
        print(f"{h:6.4f}    " + "  ".join(f"{v:8.3f}" for v in sl) + f"    {kappa:.2f}", flush=True)
    print("sqrt(dt) x kappa: " + "  ".join(f"{np.sqrt(np.sqrt(dts[i] * dts[i + 1])) * kappa:8.3f}" for i in range(len(dts) - 1)))


# Vibration (omega_e) and rotation (B_e) constants in 1/cm of the ground states, NIST Chemistry WebBook
# (constants of diatomic molecules, Huber and Herzberg; IDs C1333740, C7782390, C13983205; fetched 2026-11-29).
NIST_DIATOMIC = {"H2": (4401.213, 60.8530), "D2": (3115.50, 30.4436), "HD": (3813.15, 45.655)}


def mass_free():
    """H54: which frequencies forget the mass? A pendulum's does, because gravity pulls in proportion to
    the mass. (a) The quantum pendulum (hbar = g = L = 1, mass m): the level spacing is 1 whatever the
    mass, but the next term, -(n + 1) / (8 m) for the spacing above level n, brings the mass back: a light
    bob cannot swing as little as a heavy one (zero-point swing ~ 1/sqrt(m)), and a pendulum's period
    grows with its swing. (b) In an atom the force goes with the charge, not the mass, and nothing
    cancels: every frequency is proportional to the (reduced) mass; 1s-2s = (3/8) mu. (c) A molecule's
    vibration goes as 1/sqrt(mass) and its rotation as 1/mass, with the same spring: H2, HD, D2 measured
    (NIST) against the masses alone."""
    from scipy.linalg import eigh_tridiagonal
    from scipy import constants as C
    N = 16000
    th = np.linspace(-np.pi, np.pi, N + 2)[1:-1]
    h = th[1] - th[0]
    print("(a) quantum pendulum:  mass   spacings E1-E0, E2-E1, E3-E2      1 - (n+1)/(8 m)                zero-point swing (rms angle)")
    for m in (10.0, 20.0, 50.0, 200.0, 1000.0):
        e, v = eigh_tridiagonal(1 / (m * h * h) + m * (1 - np.cos(th)), np.full(N - 1, -0.5 / (m * h * h)), select="i", select_range=(0, 3))
        d = np.diff(e)
        print(f"                       {m:6.0f} " + "  ".join(f"{x:.5f}" for x in d) + "        " + "  ".join(f"{1 - (n + 1) / (8 * m):.5f}" for n in range(3))
              + f"        {np.sqrt(np.sum(th ** 2 * v[:, 0] ** 2)):.4f}", flush=True)
    print("(b) atom, reduced mass mu:  mu     1s-2s from the grid   (3/8) mu")
    hh, R = 0.01, 60.0
    r = hh * np.arange(1, int(R / hh))
    for mu in (0.5, 1.0, 2.0):
        e = eigh_tridiagonal(1 / (mu * hh * hh) - 1 / r, np.full(len(r) - 1, -0.5 / (mu * hh * hh)), select="i", select_range=(0, 1))[0]
        print(f"                            {mu:.1f}    {e[1] - e[0]:.5f}               {0.375 * mu:.5f}", flush=True)
    me, mp, mmu = C.m_e, C.m_p, C.physical_constants["muon mass"][0]
    print(f"    reduced mass in electron masses: hydrogen {mp / (mp + me):.6f}, positronium 0.5, muonic hydrogen {mmu * mp / (mmu + mp) / me:.3f}: "
          f"muonic hydrogen's frequencies are {mmu * mp / (mmu + mp) / (me * mp / (mp + me)):.2f} times hydrogen's")
    mH = C.m_p + C.m_e
    mD = C.physical_constants["deuteron mass"][0] + C.m_e
    red = {"H2": mH / 2, "D2": mD / 2, "HD": mH * mD / (mH + mD)}
    print("(c) molecule   vibration (1/cm)   ratio to H2 measured   sqrt(mass ratio)   rotation (1/cm)   ratio measured   mass ratio")
    for k in ("H2", "HD", "D2"):
        w, B = NIST_DIATOMIC[k]
        print(f"    {k:3s}        {w:9.3f}          {w / NIST_DIATOMIC['H2'][0]:.5f}                {np.sqrt(red['H2'] / red[k]):.5f}            {B:8.4f}          "
              f"{B / NIST_DIATOMIC['H2'][1]:.5f}          {red['H2'] / red[k]:.5f}")


def same_energy_same_period():
    """H55: the atom's 'same arm, same frequency': all orbits of the same energy take the same time,
    round or stretched. (a) Classical orbits at energy -1/2 with angular momentum 1 (a circle) down to 0.2
    (a needle), in the 1/r force, the spring force and a force slightly off 1/r (potential -1/r^1.1): time
    between closest approaches (radial period) and the angle turned in between (2 pi: the orbit closes).
    Prediction: 1/r: period 2 pi for every shape, closed; spring: one period for every shape AND energy,
    closing after half a turn; off 1/r: the period depends on the shape and the orbit does not close.
    (b) Quantum: the levels of the 1/r force depend on n only (l = 0, 1, 2, 5 at n = 9, 10, 11 from the
    grid), so packets of any shape return together; with the off-1/r force each l has its own levels
    (as in sodium, whose yellow line is the gap between 3s and 3p that hydrogen does not have)."""
    from scipy.linalg import eigh_tridiagonal
    def radial_period(force_pow, Ltot, E=None, r0=None):
        # potential V(r) = -1 / r^p for p > 0 (force_pow = p), or r^2 / 2 for the spring (force_pow = -2)
        V = (lambda r: 0.5 * r * r) if force_pow == -2 else (lambda r: -1 / r ** force_pow)
        dV = (lambda r: r) if force_pow == -2 else (lambda r: force_pow / r ** (force_pow + 1))
        f = lambda r: E - V(r) - Ltot ** 2 / (2 * r * r)
        rs = np.geomspace(1e-3, 50, 200001)
        s = np.sign(f(rs))
        i = np.where(np.diff(s) != 0)[0]
        rmin, rmax = brentq(f, rs[i[0]], rs[i[0] + 1]), brentq(f, rs[i[-1]], rs[i[-1] + 1])
        def rhs(t, y):
            r_, pr, ang = y
            return [pr, Ltot ** 2 / r_ ** 3 - dV(r_), Ltot / r_ ** 2]
        ev = lambda t, y: y[1]
        ev.direction = 1.0                                         # closest approach: p_r goes from - to +
        sol = solve_ivp(rhs, (0, 400), [rmin * (1 + 1e-9), 0.0, 0.0], events=ev, rtol=1e-11, atol=1e-13, max_step=0.05)
        te, ye = sol.t_events[0], sol.y_events[0]
        te, ye = te[te > 1e-3], ye[te > 1e-3]
        return te[0], ye[0][2], rmin, rmax
    print("(a) force      angular momentum   closest / farthest   time between closest approaches   angle turned / 2 pi")
    for label, p, E in (("1/r", 1.0, -0.5), ("spring", -2, 1.0), ("spring", -2, 3.0), ("off 1/r", 1.1, -0.5)):
        for Ltot in ((0.99, 0.8, 0.5, 0.2) if p != -2 else ((0.99, 0.5) if E == 1.0 else (2.97, 1.0))):
            T, ang, rmin, rmax = radial_period(p, Ltot, E)
            print(f"    {label:8s}   {Ltot:.2f}               {rmin:.3f} / {rmax:.3f}        {T:.5f}                           {ang / (2 * np.pi):.5f}", flush=True)
    print("(b) levels n = 9, 10, 11 (energy x 1000) for different l:")
    h, R = 0.05, 600.0
    r = h * np.arange(1, int(R / h))
    for label, p in (("1/r", 1.0), ("off 1/r", 1.1)):
        for l in (0, 1, 2, 5):
            e = eigh_tridiagonal(1 / h ** 2 - 1 / r ** p + l * (l + 1) / (2 * r * r), np.full(len(r) - 1, -0.5 / h ** 2),
                                 select="i", select_range=(8 - l, 10 - l))[0]
            print(f"    {label:8s} l = {l}:  " + "  ".join(f"{1000 * x:.4f}" for x in e) + f"     spacing 11-9: {1000 * (e[2] - e[0]):.4f}", flush=True)
    print(f"    hydrogen formula -1/2n^2 x 1000: {-500 / 81:.4f}  {-500 / 100:.4f}  {-500 / 121:.4f}")


def collision_lines():
    """H56: swinging against colliding. An atom sends light of wave number k while it moves; the phase the
    receiver sees is k x(t). The atom's velocity is knocked about by collisions at the rate g (thermal
    speed s; an Ornstein-Uhlenbeck velocity, the continuum of Lean's collision chain). Prediction: the
    light's coherence falls as exp(-(k s / g)^2 (g t - 1 + exp(-g t))). Few collisions (g << k s): a
    Gaussian, exp(-(k s t)^2 / 2), the Doppler line of width k s. Many collisions (g >> k s): an
    exponential, exp(-D k^2 t) with the diffusion coefficient D = s^2 / g: the line is NARROWER the more
    the atom collides, because it gets nowhere (Dicke). (b) Collisions that jolt the phase of the swing
    itself by eta, at the rate nu, do the opposite: the coherence falls as exp(-nu (1 - cos eta) t) and
    the frequency shifts by nu sin eta: a broader, shifted line (pressure broadening)."""
    rng = np.random.default_rng(11)
    N, k, s = 40000, 1.0, 1.0
    print("(a) collision rate   time to fall to 1/e: measured   formula   Doppler sqrt(2)/(k s)   diffusion 1/(D k^2)   largest gap between measured and formula")
    for g in (0.01, 0.1, 1.0, 10.0, 100.0):
        F = lambda t: np.exp(-(k * s / g) ** 2 * (g * t - 1 + np.exp(-g * t)))
        te = brentq(lambda t: F(t) - np.exp(-1), 1e-6, 1e6)
        steps = 400
        dt = 3 * te / steps
        a = np.exp(-g * dt)
        v = rng.normal(0, s, N)
        x = np.zeros(N)
        Cm = [1.0]
        # exact update of the pair (x, v) over dt for the Ornstein-Uhlenbeck process
        var_v = s * s * (1 - a * a)
        var_x = s * s / g ** 2 * (2 * g * dt - 3 + 4 * a - a * a)
        cov = s * s / g * (1 - a) ** 2
        Lc = np.linalg.cholesky(np.array([[var_x, cov], [cov, var_v]]) + 1e-300 * np.eye(2))
        for _ in range(steps):
            z = rng.normal(size=(2, N))
            x = x + v * (1 - a) / g + Lc[0, 0] * z[0]
            v = v * a + Lc[1, 0] * z[0] + Lc[1, 1] * z[1]
            Cm.append(np.mean(np.cos(k * x)))
        Cm = np.array(Cm)
        ts = dt * np.arange(steps + 1)
        i = np.argmax(Cm < np.exp(-1))
        tm = ts[i - 1] + (Cm[i - 1] - np.exp(-1)) / (Cm[i - 1] - Cm[i]) * dt
        print(f"    {g:7.2f}          {tm:10.4f}                    {te:10.4f}   {np.sqrt(2) / (k * s):.4f}                  {g / (s * s * k * k):10.4f}            {np.max(np.abs(Cm - F(ts))):.4f}", flush=True)
    print("(b) phase jolt eta   rate nu   decay rate measured   nu (1 - cos eta)   shift measured   nu sin eta")
    for eta, nu in ((0.3, 1.0), (1.0, 1.0), (np.pi, 1.0), (0.3, 5.0)):
        T, steps = 3.0 / (nu * (1 - np.cos(eta))), 300
        dt = T / steps
        ph = np.zeros(N)
        zs = [1.0 + 0j]
        for _ in range(steps):
            ph += eta * rng.poisson(nu * dt, N)
            zs.append(np.mean(np.exp(1j * ph)))
        zs = np.array(zs)
        ts = dt * np.arange(steps + 1)
        dec = -np.polyfit(ts, np.log(np.abs(zs)), 1)[0]
        shift = np.polyfit(ts, np.unwrap(np.angle(zs)), 1)[0]
        print(f"    {eta:.2f}               {nu:.1f}       {dec:.4f}                {nu * (1 - np.cos(eta)):.4f}             {shift:+.4f}          {nu * np.sin(eta):+.4f}", flush=True)


def what_sets_distance():
    """H57: which rotation sets the electron's distance from the nucleus? (a) The wave has to fit round
    the nucleus: the shell number n sets the scale n^2. (b) The orbital rotation l moves it within the
    shell: mean distance (3 n^2 - l (l + 1)) / 2: the more it goes round, the less it swings in and out,
    and the circular orbit l = n - 1 is most often found at exactly n^2 (Bohr's orbit). (c) The electron's
    own spin moves it hardly at all: 2p with spin against the orbit (j = 1/2) and with it (j = 3/2) differ
    in mean distance and in energy by a part of order alpha^2 = 5e-5; the energy gap is alpha^2 / 32.
    (The spin's large effect is indirect: two electrons of opposite spin share an orbit, the third has
    to go to the next shell.)"""
    from scipy.linalg import eigh_tridiagonal
    from scipy import constants as C
    h, R = 0.02, 150.0
    r = h * np.arange(1, int(R / h))
    print("(a, b)  n  l   mean distance from the grid   (3 n^2 - l (l + 1)) / 2   most likely distance")
    for n in (1, 2, 3, 4):
        for l in range(n):
            e, v = eigh_tridiagonal(1 / h ** 2 - 1 / r + l * (l + 1) / (2 * r * r), np.full(len(r) - 1, -0.5 / h ** 2),
                                    select="i", select_range=(n - l - 1, n - l - 1))
            p = v[:, 0] ** 2
            tail = f"{r[np.argmax(p)]:.2f}" + ("   (circular orbit: n^2 = %d)" % (n * n) if l == n - 1 else "")
            print(f"        {n}  {l}   {np.sum(r * p):.4f}                        {(3 * n * n - l * (l + 1)) / 2:.1f}                       {tail}", flush=True)
    def mean_r(n, kappa, alpha):
        w = dirac(n, kappa, alpha)
        def rhs(x, y):
            V, dV = pot(x)
            return [-(kappa / x) * y[0] + (1 + 0.5 * alpha ** 2 * (w - V)) * y[1], (kappa / x) * y[1] - 2 * (w - V) * y[0],
                    x * (y[0] ** 2 + 0.25 * alpha ** 2 * y[1] ** 2), y[0] ** 2 + 0.25 * alpha ** 2 * y[1] ** 2]
        s = 1e-6
        start = ([s ** (-kappa), 0.0] if kappa < 0 else [s ** (kappa + 1), (2 * kappa + 1) * s ** kappa]) + [0.0, 0.0]
        y = solve_ivp(rhs, (s, 12.0 * n * n), start, method="DOP853", rtol=1e-12, atol=1e-30).y[:, -1]
        return w, y[2] / y[3]
    print("(c) 2p with the spin against the orbit (j = 1/2) and with it (j = 3/2), from our Dirac solver:")
    print("    alpha      mean distance j=1/2   j=3/2      difference / alpha^2   energy gap / alpha^2   (1/32 = 0.03125)")
    for al in (C.fine_structure, 0.05, 0.1):
        (w1, r1), (w3, r3) = mean_r(2, 1, al), mean_r(2, -2, al)
        print(f"    {al:.6f}   {r1:.6f}              {r3:.6f}   {(r3 - r1) / al ** 2:.4f}                 {(w3 - w1) / al ** 2:.5f}", flush=True)
    print(f"    at the real alpha the two distances differ by {abs(r3 - r1) and abs(mean_r(2, -2, C.fine_structure)[1] - mean_r(2, 1, C.fine_structure)[1]) / 5:.1e} of the distance")


# Atomic weight and density (g/cm^3) from PubChem's periodic table (https://pubchem.ncbi.nlm.nih.gov/rest/pug/periodictable/JSON);
# wavelength (nm) where thin films of the alkali metals begin to let ultraviolet light through, R. W. Wood 1933 (as quoted
# with Zener's free-electron values in Nature 132, 968); London penetration depths (nm) from HyperPhysics
# (hyperphysics.gsu.edu/hbase/solids/chrlen.html, attributed to Meservey and Schwartz). All fetched 2026-11-29.
METALS = {"Li": (7.0, 0.534), "Na": (22.9897693, 0.97), "K": (39.0983, 0.89), "Rb": (85.468, 1.53), "Cs": (132.905452, 1.93),
          "Al": (26.981538, 2.70), "Sn": (118.71, 7.287), "Pb": (207.0, 11.342), "Cd": (112.41, 8.69)}
WOOD_EDGE_NM = {"Li": 205.0, "Na": 210.0, "K": 315.0, "Rb": 360.0, "Cs": 440.0}
LONDON_NM = {"Al": (16.0, 3), "Sn": (34.0, 4), "Pb": (37.0, 4), "Cd": (110.0, 2)}   # measured depth, outer electrons per atom


def metals():
    """H58: light with mass in real metals (H38 and H48 against measurements). The outer electrons of a
    metal are a sea of free charges with wp^2 = n e^2 / (eps0 m), n from the density and the atomic weight
    alone. (a) Alkali metals (one outer electron): light below wp cannot enter, light above passes:
    they should turn transparent in the ultraviolet at the wavelength 2 pi c / wp. (b) In a superconductor
    the sea moves without friction even for a steady field, and a magnetic field dies away inside over
    c / wp (the range of a force carried by a particle of mass hbar wp / c^2, H48), counting all outer
    electrons. Nothing is fitted; the model ignores the inner electrons and the lattice's hold on the
    outer ones, so tens of per cent are expected."""
    from scipy import constants as C
    def wp(sym, per_atom):
        A, rho = METALS[sym]
        n = per_atom * rho * 1e6 / A * C.N_A
        return np.sqrt(n * C.e ** 2 / (C.epsilon_0 * C.m_e)), n
    print("(a) metal   electrons / m^3   hbar wp (eV) = the light's rest energy inside   edge predicted (nm)   measured (nm)   measured / predicted")
    for sym, edge in WOOD_EDGE_NM.items():
        w, n = wp(sym, 1)
        lam = 2 * np.pi * C.c / w * 1e9
        print(f"    {sym:2s}      {n:.3e}        {C.hbar * w / C.e:.2f}                                          {lam:6.1f}                {edge:5.0f}           {edge / lam:.2f}")
    print("(b) metal   outer electrons   c / wp predicted (nm)   measured (nm)   measured / predicted   (ratio)^2 = effective mass / share of the electrons")
    for sym, (lam_m, z) in LONDON_NM.items():
        w, n = wp(sym, z)
        lam = C.c / w * 1e9
        print(f"    {sym:2s}      {z}                 {lam:5.1f}                   {lam_m:5.0f}           {lam_m / lam:.2f}                   {(lam_m / lam) ** 2:.1f}")
    print("(c) how fast the electrons themselves go (fastest electrons of the free sea, hbar (3 pi^2 n)^(1/3) / m):")
    for sym, z in (("Na", 1), ("Al", 3), ("Sn", 4), ("Pb", 4)):
        _, n = wp(sym, z)
        vF = C.hbar * (3 * np.pi ** 2 * n) ** (1 / 3) / C.m_e
        print(f"    {sym:2s}: {vF:.3e} m/s = {vF / C.c:.4f} c; share of c in this motion (v/c)^2 = {(vF / C.c) ** 2:.1e}; "
              f"a current of 1e10 A/m^2 is a drift of {1e10 / (n * C.e):.2f} m/s")
    w, _ = wp("Na", 1)
    print(f"    in sodium the light's mass is hbar wp / c^2 = {C.hbar * w / C.c ** 2 / C.m_e:.2e} electron masses")


def freed_classical(n0, sigma, Z1=0.8, ecut=0.02, N=400000, fs=(0.375, 0.4375, 0.5, 0.5625, 0.625)):
    """The classical ensemble of freed_ensemble for any packet: rows (time / period, freed share, mean freed energy)."""
    rng = np.random.default_rng(5)
    sn = sigma / np.sqrt(2)
    n = rng.normal(n0, sn, N)
    phi0 = rng.normal(np.pi, 1 / (2 * sn), N)
    T = 2 * np.pi * n0 ** 3
    out = []
    for f in fs:
        M = np.mod(phi0 + f * T / n ** 3, 2 * np.pi)
        lo, hi = np.zeros_like(M), np.full_like(M, 2 * np.pi)
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            g = mid - np.sin(mid) - M
            lo, hi = np.where(g < 0, mid, lo), np.where(g < 0, hi, mid)
        r = n ** 2 * (1 - np.cos(0.5 * (lo + hi)))
        E = -0.5 / n ** 2 + (1 - Z1) / np.maximum(r, 1e-9)
        free = E > 0
        out.append((f, free.mean(), E[free & (E < ecut)].mean()))
    return out


def freed_scaling():
    """H42, the part left over: the waves' freed energy falls 1.9 times through the passage, the classical
    ensemble's 1.2 times. If the difference is a wave effect of a small, narrow packet it should shrink
    as the packet is made more classical: the same passage for n = 30 (spread 2.5), n = 60 (spread 5)
    and n = 60 (spread 2.5), energies in units of 1 / n^2."""
    print("packet            time / period:      0.375    0.4375   0.5      0.5625   0.625     first / last")
    for n0, sigma, span, h in ((30, 2.5, 8, 0.25), (60, 5.0, 16, 0.5), (60, 2.5, 8, 0.5)):
        ecut = 0.02 * (30 / n0) ** 2
        q = freed_energy(n0, sigma, span=span, ecut=ecut, h=h, quiet=True)
        c = freed_classical(n0, sigma, ecut=ecut)
        for label, rows in (("waves", q), ("ensemble", c)):
            e = [r_[2] * n0 ** 2 for r_ in rows]
            print(f"n = {n0}, spread {sigma}: {label:8s} energy x n^2   " + "  ".join(f"{v:.4f}" for v in e) + f"     {e[0] / e[-1]:.3f}", flush=True)
            print(f"                      {label:8s} freed share    " + "  ".join(f"{r_[1]:.4f}" for r_ in rows), flush=True)


def freed_ensemble(n0=30, sigma=2.5, Z1=0.8, N=400000):
    """H42 again: why the freed part's energy falls through the passage. Suspect: the packet is sorted.
    A classical ensemble with the packet's spread: radial orbits with n drawn around 30 (spread
    sigma / sqrt 2, the packet's) and a starting angle around the far turning point (spread 1 / (2 x that),
    the least the uncertainty allows); the same sudden drop of the charge. If the ensemble shows the fall,
    the cause is the sorting: orbits of low n have short periods and arrive first, and everything about
    them is scaled by 1 / n^2, the energy they come loose with included."""
    rng = np.random.default_rng(5)
    sn = sigma / np.sqrt(2)
    n = rng.normal(n0, sn, N)
    phi0 = rng.normal(np.pi, 1 / (2 * sn), N)
    T = 2 * np.pi * n0 ** 3
    def kepler(M):
        M = np.mod(M, 2 * np.pi)
        lo, hi = np.zeros_like(M), np.full_like(M, 2 * np.pi)
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            g = mid - np.sin(mid) - M
            lo, hi = np.where(g < 0, mid, lo), np.where(g < 0, hi, mid)
        return 0.5 * (lo + hi)
    quantum = {0.0: (1797, 0.0000, None), 0.25: (1484, 0.0005, None), 0.375: (1038, 0.052, 11.8), 0.4375: (828, 0.125, 9.5),
               0.5: (754, 0.169, 8.0), 0.5625: (835, 0.150, 7.0), 0.625: (1012, 0.097, 6.3), 0.75: (1382, 0.022, None)}
    print("time / period   mean r: ensemble (waves)   freed share: ensemble (waves)   freed energy x 1e4: ensemble (waves)   mean n of the freed   their mean r   energy x n^2")
    for f, (qr, qs, qe) in quantum.items():
        eta = kepler(phi0 + f * T / n ** 3)
        r = n ** 2 * (1 - np.cos(eta))
        E = -0.5 / n ** 2 + (1 - Z1) / np.maximum(r, 1e-9)
        free = E > 0
        cut = free & (E < 0.02)                                    # the wave calculation counted free states up to 0.02
        en = f"{1e4 * E[cut].mean():5.2f} ({qe})" if qe else "   -"
        tail = f"{n[free].mean():.2f}                 {r[free].mean():6.1f}         {E[cut].mean() * n[free].mean() ** 2:.3f}" if free.sum() > 100 else ""
        print(f"{f:6.4f}          {r.mean():7.1f} ({qr})           {free.mean():.4f} ({qs:.4f})               {en:22s}               {tail}", flush=True)


def critical_charge():
    """H59: where the Dirac ground state ends. For a point nucleus the 1s energy sqrt(1 - (Z alpha)^2)
    reaches 0 at Z = 137 and the solution stops (H46: the orbit takes all of c). A nucleus with a size
    keeps the state alive; its energy goes on falling and reaches -mc^2 at a critical charge, beyond
    which the empty state lies in the sea of negative energies and the field makes pairs by itself (H51
    without the push). Our solver with a uniformly charged nucleus of radius 1.2 A^(1/3) fm, A = 2.5 Z (both
    rules from memory; the answer is tried against other radii). The literature's value, about 170, we
    also had only from memory."""
    global X0
    from scipy import constants as C
    lam = C.physical_constants["reduced Compton wavelength"][0] * 1e15          # fm
    def energy(Z, scale=1.0):
        global X0
        za = Z * C.fine_structure
        old = X0
        X0 = scale * 1.2 * (2.5 * Z) ** (1 / 3) / lam * za
        x_end = 400.0
        def rhs(xx, y, w):
            V, _ = pot(xx)
            return [(1 / xx) * y[0] + (1 + 0.5 * za ** 2 * (w - V)) * y[1], -(1 / xx) * y[1] - 2 * (w - V) * y[0]]
        def end(w):
            kap = np.sqrt(max(-w * (2 + za * za * w), 1e-12))
            return [1e-12, -1e-12 * (kap + 1 / x_end) / (1 + 0.5 * za ** 2 * (w + 1 / x_end))]
        g = lambda w: _match(rhs, [1e-6, 0.0], (x_end, end), 1.0, w)
        ws = np.linspace(-2 / za ** 2 * 0.998, -0.02, 240)          # from just above -mc^2 upward: the first root is 1s
        out, prev = np.nan, g(ws[0])
        for j in range(1, len(ws)):
            cur = g(ws[j])
            if np.sign(cur) != np.sign(prev):
                out = 1 + za * za * brentq(g, ws[j - 1], ws[j], xtol=1e-13)
                break
            prev = cur
        X0 = old
        return out
    def crossing(Zlist, scale=1.0):
        Es = []
        for Z in Zlist:
            E = energy(Z, scale)
            if Es and not E < Es[-1]:                              # the 1s state has left the range: what is found is 2s
                break
            Es.append(E)
        Zk = np.array(Zlist[:len(Es)], float)
        return Zk, np.array(Es), np.polyval(np.polyfit(Es[-3:], Zk[-3:], 2), -1.0)
    print("Z      Z alpha   nucleus (fm)   E(1s) / mc^2   point nucleus sqrt(1 - (Z alpha)^2)")
    Zk, Es, Zc = crossing([82, 100, 120, 137, 150, 160, 164, 166, 168, 169, 170, 171, 172])
    for Z, E in zip(Zk, Es):
        za = Z * C.fine_structure
        print(f"{int(Z):4d}   {za:.4f}    {1.2 * (2.5 * Z) ** (1 / 3):5.2f}          {E:+.4f}        {np.sqrt(1 - za * za) if za < 1 else float('nan'):.4f}", flush=True)
    print(f"the 1s energy reaches -mc^2 at Z = {Zc:.1f} (curve through the last three; beyond it the lowest state found is 2s)")
    for scale in (0.8, 1.25):
        Zk, Es, Zc = crossing(list(range(160, 184, 2)), scale)
        print(f"with the nucleus {scale} times as large: " + "  ".join(f"{int(z)}: {e:+.3f}" for z, e in zip(Zk[-4:], Es[-4:])) + f"; reaches -mc^2 at Z = {Zc:.1f}", flush=True)


def twin_clocks():
    """H60: the twin paradox in a chain of pendulums. Two identical clocks of H53 (pulsating pairs, rest
    frequency 0.6) in one chain with a fixed end. Clock A stays where it is. Clock B leaves at speed v,
    is thrown back by the end of the chain (a fixed end reflects it whole), and returns. Both are read by
    counting the swings at their own centres. Prediction: between B's leaving and its return, B has made
    1 / gamma as many swings as A. The turn at the wall is not free (the clock meets its own mirror image
    there), so two trips of different length are made and the difference taken: (B's extra swings) /
    (A's extra swings) = sqrt(1 - v^2)."""
    w, dx = 0.6, 0.04
    dt = 0.5 * dx
    eps = 1e-5
    def trip(v, far):
        xa, xb = 30.0, 60.0
        x = np.arange(0.0, xb + far + dx / 2, dx)
        f = lambda t: _breather(x - xa, t, w) + _breather(x - xb, t, w, v)
        phi = f(0.0)
        vel = (f(eps) - f(-eps)) / (2 * eps)
        phi[0] = phi[-1] = 0.0
        def acc(p):
            a = np.zeros_like(p)
            a[1:-1] = (p[2:] - 2 * p[1:-1] + p[:-2]) / dx ** 2 - np.sin(p[1:-1])
            return a
        a = acc(phi)
        ia = int(round(xa / dx))
        cb, out = xb, []
        T = 2 * far / v * 1.04 + 20
        for step in range(int(T / dt) + 1):
            if step % 4 == 0:
                m = (np.abs(x - cb) < 8.0) & (x > 45.0)
                e = 0.5 * vel[m] ** 2 + 0.5 * np.gradient(phi[m], dx) ** 2 + 1 - np.cos(phi[m])
                cb = np.sum(x[m] * e) / np.sum(e)
                out.append((step * dt, phi[ia], cb, np.interp(cb, x, phi)))
            vel += 0.5 * dt * a
            phi += dt * vel
            a = acc(phi)
            vel += 0.5 * dt * a
        t, sa, cb_, sb = np.array(out).T
        k = np.where((cb_[1:] <= xb) & (cb_[:-1] > xb) & (t[1:] > far / v))[0][0]     # B passes its starting place on the way back
        t_back = t[k] + (cb_[k] - xb) / (cb_[k] - cb_[k + 1]) * (t[k + 1] - t[k])
        def swings(s):
            z = np.where((np.sign(s[1:]) != np.sign(s[:-1])) & (t[1:] <= t_back))[0]
            tz = t[z] - s[z] * (t[z + 1] - t[z]) / (s[z + 1] - s[z])
            return (len(tz) - 1 + (tz[0] - 0.0) / (tz[1] - tz[0]) + (t_back - tz[-1]) / (tz[-1] - tz[-2])) / 2
        return t_back, swings(sa), swings(sb), cb_.max()
    print("speed   trip   B away for   B turned at   A's swings   B's swings   B / A")
    for v in (0.3, 0.6, 0.8):
        r1 = trip(v, 60.0)
        r2 = trip(v, 150.0)
        for label, r in (("short", r1), ("long", r2)):
            print(f"{v:.1f}     {label:5s}  {r[0]:8.2f}     {r[3]:7.2f}       {r[1]:8.3f}     {r[2]:8.3f}     {r[2] / r[1]:.4f}", flush=True)
        print(f"        long minus short: A {r2[1] - r1[1]:.3f} swings more, B {r2[2] - r1[2]:.3f}; ratio {(r2[2] - r1[2]) / (r2[1] - r1[1]):.4f}; "
              f"sqrt(1 - v^2) = {np.sqrt(1 - v * v):.4f}", flush=True)


def bound_line():
    """H61: an atom held by a spring keeps part of its line perfectly sharp. As in H56 the atom sends light
    of wave number k and the receiver sees the phase k x(t), but now the atom swings on a spring
    (frequency W, thermal spread sigma in position) while collisions knock it at the rate g. For any
    Gaussian motion the coherence is exp(-k^2 <(x(t) - x(0))^2> / 2); here that is
    exp(-k^2 sigma^2 (1 - rho(t))), rho(t) = exp(-g t / 2)(cos w1 t + (g / 2 w1) sin w1 t) the swing's own
    memory, w1 = sqrt(W^2 - g^2 / 4). Prediction: however long one waits and however hard the atom is
    knocked, the coherence settles at exp(-k^2 sigma^2) (and never dips below exp(-2 k^2 sigma^2) on the
    way): that share of the light comes out unshifted and sharp (the recoil-free share of the Moessbauer effect, the Debye-Waller factor of
    X-rays from a warm crystal). A free atom keeps nothing (H56). The share depends only on how far the
    atom strays compared with the wavelength."""
    rng = np.random.default_rng(13)
    N, W, s = 40000, 1.0, 1.0
    sigma = s / W
    print("k sigma   knocks g   coherence late (t = 60 to 80): measured   exp(-k^2 sigma^2)   largest gap to the formula over the whole run   lowest value measured / formula")
    for g in (0.2, 1.0):
        dt = 0.01
        a = np.exp(-g * dt)
        x = rng.normal(0, sigma, N); v = rng.normal(0, s, N)
        x0 = x.copy()
        ks = np.array([0.5, 1.0, 1.5, 2.0])
        rec, ts = [], []
        for step in range(int(80 / dt) + 1):
            if step % 20 == 0:
                rec.append(np.cos(np.outer(ks, x - x0)).mean(1)); ts.append(step * dt)
            v -= 0.5 * dt * W * W * x
            x += 0.5 * dt * v
            v = a * v + np.sqrt(1 - a * a) * s * rng.normal(size=N)
            x += 0.5 * dt * v
            v -= 0.5 * dt * W * W * x
        rec, ts = np.array(rec), np.array(ts)
        w1 = np.sqrt(W * W - g * g / 4)
        rho = np.exp(-g * ts / 2) * (np.cos(w1 * ts) + g / (2 * w1) * np.sin(w1 * ts))
        for j, k in enumerate(ks):
            F = np.exp(-(k * sigma) ** 2 * (1 - rho))
            late = ts >= 60
            print(f"{k * sigma:4.1f}      {g:.1f}        {rec[late, j].mean():.4f}                                   {np.exp(-(k * sigma) ** 2):.4f}              "
                  f"{np.max(np.abs(rec[:, j] - F)):.4f}                                            {rec[:, j].min():.4f} / {F.min():.4f}", flush=True)


def gap_threshold():
    """H62: below the mass, energy gets in only as particles, and only above a threshold. The pendulum
    chain's small waves have a mass (omega^2 = 1 + k^2, the plasma of H38): shaken at its end at a
    frequency below 1, the chain lets nothing through; the swing dies away as exp(-x sqrt(1 - omega^2)).
    That is the linear story. Prediction for the real chain: the dying-away profile is the tail of a
    clock of H53 sitting at the end, whose largest possible swing is 4 arctan(sqrt(1 - omega^2) / omega)
    (formula from memory); shaken harder than that, no such profile exists, and the end sheds clocks
    (and twists), which carry energy in. So the energy passed is zero up to that amplitude and jumps
    there, in lumps."""
    dx = 0.05
    dt = 0.5 * dx
    x = np.arange(0.0, 320.0 + dx / 2, dx)
    far = x > 20.0
    damp = np.where(x > 280.0, 0.05 * ((x - 280.0) / 40.0) ** 2, 0.0)
    def passed(A, w, T=260.0, ramp=60.0):
        phi = np.zeros_like(x); vel = np.zeros_like(x)
        def acc(p, v):
            a = np.zeros_like(p)
            a[1:-1] = (p[2:] - 2 * p[1:-1] + p[:-2]) / dx ** 2 - np.sin(p[1:-1])
            return a - damp * v
        a = acc(phi, vel)
        for step in range(int(T / dt)):
            t = (step + 1) * dt
            vel += 0.5 * dt * a
            phi += dt * vel
            phi[0] = A * min(t / ramp, 1.0) * np.sin(w * t)
            a = acc(phi, vel)
            vel += 0.5 * dt * a
        e = 0.5 * vel ** 2 + 0.5 * np.gradient(phi, dx) ** 2 + 1 - np.cos(phi)
        return np.sum(e[far]) * dx, np.max(np.abs(phi[far]))
    for w in (0.9, 0.6):
        As = 4 * np.arctan(np.sqrt(1 - w * w) / w)
        print(f"shaking frequency {w}: predicted threshold {As:.4f}; one clock of this frequency weighs {16 * np.sqrt(1 - w * w):.2f}, a twist 8")
        print("    amplitude / threshold   energy beyond x = 20   largest swing there")
        for f in (0.5, 0.8, 0.9, 0.95, 1.05, 1.1, 1.2, 1.5):
            E, m = passed(f * As, w)
            print(f"    {f:.2f}                    {E:9.4f}              {m:.3f}", flush=True)
        lo, hi = 0.9 * As, 1.2 * As
        for _ in range(7):
            mid = 0.5 * (lo + hi)
            if passed(mid, w)[1] > 2.0:                             # a lump (swing of more than 2) has come through
                hi = mid
            else:
                lo = mid
        print(f"    threshold found by halving: between {lo:.4f} and {hi:.4f} ({lo / As:.4f} to {hi / As:.4f} of the predicted)", flush=True)
        e1, e2 = passed(0.5 * As, w)[0], passed(0.8 * As, w)[0]
        print(f"    below the threshold the energy passed grows as amplitude^{np.log(e2 / e1) / np.log(1.6):.1f} (a third harmonic, at {3 * w:.1f} above the gap, would give 6)", flush=True)


def kink_diffusion(chains=400, cases=((0.05, 0.2), (0.1, 0.2), (0.05, 0.4), (0.02, 0.1))):
    """H63: a particle made of vibration, knocked about by vibration, diffuses by Einstein's formula with
    its own mass. The twist of H50 in a chain kept warm (every pendulum gets friction g and random kicks
    of temperature T, far below the twist's rest energy 8). Prediction: its place wanders as a Brownian
    particle's, <dX^2> = 2 D t with D = T / (M g), M = 8 the twist's mass: the mass that set its inertia
    in H50 sets its diffusion here. Its place is read from the mean angle of the whole chain (each twist
    passing a pendulum turns it once round), which needs no fitting."""
    rng = np.random.default_rng(17)
    dx, L = 0.1, 60.0
    dt = 0.5 * dx
    x = np.arange(-L / 2, L / 2 + dx / 2, dx)
    print("temperature   friction   D measured (slope of <dX^2> / 2 between t = 100 and 400)   T / (8 g)   ratio   <dX^2> at t = 400")
    for T, g in cases:
        phi = np.tile(4 * np.arctan(np.exp(x)), (chains, 1))
        vel = np.zeros_like(phi)
        a_ = np.exp(-g * dt)
        kick = np.sqrt((1 - a_ * a_) * T / dx)
        def acc(p):
            a = np.zeros_like(p)
            a[:, 1:-1] = (p[:, 2:] - 2 * p[:, 1:-1] + p[:, :-2]) / dx ** 2 - np.sin(p[:, 1:-1])
            return a
        place = lambda p: L / 2 - (np.sum(p, axis=1) - 0.5 * (p[:, 0] + p[:, -1])) * dx / (2 * np.pi)
        X0_ = place(phi)
        a = acc(phi)
        ts, msd = [], []
        for step in range(int(400 / dt) + 1):
            if step % 200 == 0:
                d = place(phi) - X0_
                ts.append(step * dt); msd.append(np.mean(d * d))
            vel += 0.5 * dt * a
            phi[:, 1:-1] += 0.5 * dt * vel[:, 1:-1]
            vel[:, 1:-1] = a_ * vel[:, 1:-1] + kick * rng.normal(size=(chains, len(x) - 2))
            phi[:, 1:-1] += 0.5 * dt * vel[:, 1:-1]
            a = acc(phi)
            vel += 0.5 * dt * a
            vel[:, 0] = vel[:, -1] = 0.0
        ts, msd = np.array(ts), np.array(msd)
        m = ts >= 100
        D = np.polyfit(ts[m], msd[m], 1)[0] / 2
        print(f"{T:.2f}          {g:.1f}        {D:.5f} +- {D * np.sqrt(2 / chains):.5f}                                        {T / (8 * g):.5f}     {D / (T / (8 * g)):.3f}   {msd[-1]:.2f}", flush=True)


def kink_diffusion_fine():
    """H63 again: is the small deficit real? Four times as many chains, at three temperatures."""
    kink_diffusion(1600, ((0.05, 0.2), (0.1, 0.2), (0.2, 0.2)))


def plate_sync(N=10):
    """H64: pendulums on a movable plate. N self-driven pendulums (clocks with an escapement), each with
    its own frequency (spread 1 %), stand on one plate; each alone keeps its own time. Prediction: on a
    heavy plate they drift apart for ever; on a light enough one they fall into step (the order
    |mean of exp(i phase)| goes to 1 and the spread of their frequencies to 0). (a) The first model:
    small swings (x'' + mu (x^2 - 1) x' + w_i^2 x = -X''), the plate on a weak spring with friction.
    (b) Real pendulums (sin of the angle; the plate pushes through cos, the pendulums push back through
    the acceleration of sin), plate free to roll, for several plate masses and several sizes of swing
    (the escapement holds the swing near 2 th0), and with the pendulum's two departures from a small
    swing (a restoring force sin x instead of x; a push on and from the plate through cos x) switched
    on one at a time. (c) The idealised case where every swinger feels the
    mean of all (Kuramoto), frequencies spread as a Lorentz curve of width g: in step only above the
    coupling K_c = 2 g, with the order sqrt(1 - K_c / K) (both formulas from memory)."""
    rng = np.random.default_rng(19)
    ws = 1 + 0.01 * rng.normal(size=N)
    a0, b0 = rng.uniform(0, 2 * np.pi, N), rng.uniform(0, 2 * np.pi, N)
    def run(M, mu, real, c=0.0, K=0.0, T=3000.0, th0=0.6, spring="real", push="real"):
        m = 1.0
        def rhs(t, y):
            x, v, X, V = y[:N], y[N:2 * N], y[-2], y[-1]
            if real:
                g = -mu * ((x / th0) ** 2 - 1) * v - ws ** 2 * (np.sin(x) if spring == "real" else x)
                cx, cf = (np.cos(x), np.sin(x) * v * v) if push == "real" else (np.ones(N), 0.0)
                A = (-c * V - K * X - m * np.sum(cx * g - cf)) / (M + N * m - m * np.sum(cx ** 2))
                return np.concatenate([v, g - cx * A, [V, A]])
            f = -mu * (x * x - 1) * v - ws ** 2 * x
            A = (-c * V - K * X - m * f.sum()) / M
            return np.concatenate([v, f - A, [V, A]])
        amp = th0 if real else 2.0
        sol = solve_ivp(rhs, (0, T), np.concatenate([amp * np.cos(a0), amp * np.sin(b0), [0, 0]]), method="DOP853", rtol=1e-8, atol=1e-10,
                        t_eval=np.linspace(0, T, int(T * 4) + 1))
        x, v = sol.y[:N], sol.y[N:2 * N]
        ph = np.unwrap(np.arctan2(-v, x), axis=1)
        late = sol.t > 0.75 * T
        freq = np.array([np.polyfit(sol.t[late], ph[i, late], 1)[0] for i in range(N)])
        order = np.abs(np.exp(1j * ph).mean(0))
        X = sol.y[-2, late] - np.polyval(np.polyfit(sol.t[late], sol.y[-2, late], 1), sol.t[late])   # a free plate may roll steadily
        return freq.std(), order[late].mean(), np.sqrt(np.mean(X ** 2)), freq.mean(), np.abs(x[:, late]).max()
    print(f"own frequencies of the {N} pendulums: spread {ws.std():.4f} around {ws.mean():.4f}")
    print("(a) small swings, plate on a spring with friction:")
    print("    plate mass   escapement   spread of their frequencies at the end   order (1 = all in step)   the plate's swing (rms)")
    for M, mu in ((10000.0, 0.3), (1000.0, 0.3), (100.0, 0.3), (30.0, 0.3)):
        f, o, px = run(M, mu, False, c=0.02 * M, K=0.04 * M)[:3]
        print(f"    {M:8.0f}     {mu:.1f}          {f:.5f}                                  {o:.3f}                     {px:.4f}", flush=True)
    print("(b) real pendulums, plate free to roll:")
    print("    plate mass   escapement   spread of their frequencies at the end   order (1 = all in step)   the plate's swing (rms)")
    for M, mu in ((100000.0, 0.1), (1000.0, 0.1), (300.0, 0.1), (100.0, 0.1), (30.0, 0.1), (30.0, 0.0)):
        f, o, px = run(M, mu, True)[:3]
        print(f"    {M:8.0f}     {mu:.1f}          {f:.5f}                                  {o:.3f}                     {px:.4f}", flush=True)
    print(f"    the same, plate mass 30, by size of swing (random phases would give the order {np.sqrt(np.pi / (4 * N)):.2f}):")
    print("    largest swing (radians)   spread of their frequencies at the end   order    their mean frequency")
    for th0 in (0.05, 0.15, 0.2, 0.25, 0.3, 0.6):
        f, o, px, fm, sw = run(30.0, 0.1, True, th0=th0)
        print(f"    {sw:.3f}                     {f:.5f}                                  {o:.3f}    {fm:.4f}", flush=True)
    print("    which part of being a real pendulum matters (plate mass 30):")
    print("    escapement amplitude th0   restoring force   push on and from the plate   spread of their frequencies   order")
    for th0 in (0.3, 0.6):
        for spring, push in (("real", "real"), ("linear", "real"), ("real", "linear"), ("linear", "linear")):
            f, o = run(30.0, 0.1, True, th0=th0, spring=spring, push=push)[:2]
            print(f"    {th0:.1f}                        {spring:6s}            {push:6s}                       {f:.5f}                       {o:.3f}", flush=True)
    n, g = 4000, 0.05
    om = g * np.tan(np.pi * (np.linspace(0.001, 0.999, n) - 0.5))
    print("(c) every swinger feels the mean of all:  K / K_c   order measured   sqrt(1 - K_c / K)")
    for ratio in (0.5, 0.9, 1.2, 1.5, 2.0, 4.0):
        K = ratio * 2 * g
        th = np.random.default_rng(23).uniform(0, 2 * np.pi, n)
        d = lambda th_: om + K * np.imag(np.mean(np.exp(1j * th_)) * np.exp(-1j * th_))
        dt, rs = 0.02, []
        for step in range(int(600 / dt)):
            k1 = d(th); k2 = d(th + 0.5 * dt * k1); k3 = d(th + 0.5 * dt * k2); k4 = d(th + dt * k3)
            th = th + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            if step * dt > 400 and step % 25 == 0:
                rs.append(abs(np.mean(np.exp(1j * th))))
        print(f"                                           {ratio:.1f}       {np.mean(rs):.3f}            {np.sqrt(max(1 - 1 / ratio, 0)):.3f}", flush=True)


def spins_in_step(L=64, sweeps=3000):
    """H65: spins fall into step below a temperature. Spins on a square lattice, each up or down, each
    preferring to agree with its four neighbours (energy -1 per agreeing pair), shaken by a temperature T
    (Metropolis, chessboard updates). Prediction: above T_c = 2 / ln(1 + sqrt 2) = 2.269 they point every
    way and the net magnetisation is nothing; below, they agree, with the magnetisation
    (1 - sinh(2/T)^-4)^(1/8) (Onsager's and Yang's exact results, which we had from memory). The same
    structure as the pendulums of H64: a pull towards agreement against a disorder, with a threshold."""
    rng = np.random.default_rng(29)
    Tc = 2 / np.log(1 + np.sqrt(2))
    ii, jj = np.indices((L, L))
    masks = [(ii + jj) % 2 == 0, (ii + jj) % 2 == 1]
    print(f"T_c = {Tc:.4f}; lattice {L} x {L}")
    print("temperature   |magnetisation| measured   exact for an endless lattice   energy per spin")
    for T in (1.0, 1.5, 2.0, 2.2, 2.27, 2.35, 2.5, 3.0, 4.0):
        sp = np.ones((L, L))
        ms, es = [], []
        for sweep in range(sweeps + 1000):
            for mk in masks:
                nb = np.roll(sp, 1, 0) + np.roll(sp, -1, 0) + np.roll(sp, 1, 1) + np.roll(sp, -1, 1)
                flip = mk & (rng.random((L, L)) < np.exp(-2 * sp * nb / T))
                sp[flip] *= -1
            if sweep >= 1000:
                ms.append(abs(sp.mean()))
                if sweep % 50 == 0:
                    es.append(-np.mean(sp * (np.roll(sp, 1, 0) + np.roll(sp, 1, 1))))
        exact = (1 - np.sinh(2 / T) ** -4) ** 0.125 if T < Tc else 0.0
        print(f"{T:5.2f}         {np.mean(ms):.4f}                     {exact:.4f}                         {np.mean(es):+.4f}", flush=True)


def in_step_shines():
    """H66: what being in step does. N identical swinging charges at one place in a line of field (light
    in one dimension, solved on a grid; each charge feels the field where it sits and the field is made
    by all of them). One charge alone loses its energy to light at the rate G = q^2 / 2. Predictions:
    (a) N charges in step lose it N times faster (the light is N^2 times stronger: superradiance, and
    the reason a laser's atoms in step are bright); (b) N charges out of step keep most of their energy
    for ever: only the part of their motion that is in step, |sum of amplitudes|^2 / (N x sum of
    squares), is sent out; the rest pushes on the field with zero sum and stays (a dark state). This is
    the arrangement the pendulums of H64 (a) fall into on a plate with friction: the plate is their
    common field."""
    q2, w0, dx = 0.02, 1.0, 0.05
    dt = 0.5 * dx
    n = 400
    mur = (dt - dx) / (dt + dx)                                    # the ends swallow what reaches them
    j0 = n // 2
    def run(amps, T=700.0):
        N = len(amps)
        x = np.real(amps).astype(float); v = -w0 * np.imag(amps).astype(float)
        E = np.zeros(n); H = np.zeros(n - 1)
        en = []
        for step in range(int(T / dt)):
            if step % 40 == 0:
                en.append((step * dt, 0.5 * np.sum(v * v + w0 * w0 * x * x)))
            H -= dt / dx * (E[1:] - E[:-1])
            e0, e1, a0, a1 = E[1], E[-2], E[0], E[-1]
            v += dt * (-w0 * w0 * x + np.sqrt(q2) * E[j0])
            x += dt * v
            E[1:-1] -= dt / dx * (H[1:] - H[:-1])
            E[j0] -= dt / dx * np.sqrt(q2) * v.sum()
            E[0] = e0 + mur * (E[1] - a0)
            E[-1] = e1 + mur * (E[-2] - a1)
        return np.array(en)
    print(f"(a) in step: one charge alone should lose energy at the rate q^2 / 2 = {q2 / 2:.4f}")
    print("    charges   rate measured   N q^2 / 2   ratio to one charge")
    base = None
    for N in (1, 2, 5, 10):
        en = run(np.ones(N, complex), T=min(700.0, 6 / (N * q2 / 2)))
        m = en[:, 1] > 0.02 * en[0, 1]
        rate = -np.polyfit(en[m, 0], np.log(en[m, 1]), 1)[0]
        base = base or rate
        print(f"    {N:3d}       {rate:.5f}         {N * q2 / 2:.5f}     {rate / base:.3f}", flush=True)
    rng = np.random.default_rng(31)
    print("(b) out of step (random phases):  charges   energy kept at the end   1 - |sum|^2 / (N sum of squares)")
    for N in (2, 5, 10, 10, 30):
        amps = np.exp(1j * rng.uniform(0, 2 * np.pi, N))
        en = run(amps, T=max(300.0, 14 / (N * q2 / 2)))
        print(f"                                    {N:3d}       {en[-1, 1] / en[0, 1]:.4f}                   {1 - abs(amps.sum()) ** 2 / (N * N):.4f}", flush=True)


def transmon():
    """H67: the superconducting qubit is the quantum pendulum of H54. A Josephson junction's phase is the
    angle of a pendulum: H = 4 E_C (n - n_g)^2 - E_J cos(phi), n the number of pairs that have crossed
    (the angular momentum), n_g a stray charge nobody controls. Predictions: (a) the pendulum formulas of
    H54: first step sqrt(8 E_J E_C) - E_C, each next step E_C smaller; that difference is what lets one
    address two levels as a qubit; (b) the stray charge shifts level m by an amount that falls as
    exp(-sqrt(8 E_J / E_C)) (the phase tunnelling once round: a twist of H50 in time), by Koch and
    others' formula E_C 2^(4m+5) / m! sqrt(2/pi) (E_J / 2 E_C)^(m/2 + 3/4) exp(-sqrt(8 E_J / E_C)) (from
    memory); so a heavy pendulum (large E_J / E_C) loses its sensitivity to charge exponentially while
    losing its unevenness only as a power: the transmon's trade."""
    from scipy.linalg import eigh_tridiagonal
    from math import factorial
    nmax = 60
    n = np.arange(-nmax, nmax + 1)
    lev = lambda EJ, ng: eigh_tridiagonal(4.0 * (n - ng) ** 2, np.full(len(n) - 1, -EJ / 2), select="i", select_range=(0, 3))[0]
    print("(a) E_J / E_C   first step   sqrt(8 E_J) - 1   second minus first step   -1 (= -E_C)   unevenness / first step")
    for r in (10.0, 20.0, 50.0, 100.0, 400.0):
        e = lev(r, 0.25)
        print(f"    {r:6.0f}      {e[1] - e[0]:8.4f}     {np.sqrt(8 * r) - 1:8.4f}          {(e[2] - e[1]) - (e[1] - e[0]):+.4f}                  -1.0000        {((e[2] - e[1]) - (e[1] - e[0])) / (e[1] - e[0]):+.4f}")
    print("(b) E_J / E_C   shift of level 0 by the stray charge   formula      shift of level 1   formula")
    for r in (5.0, 10.0, 20.0, 50.0, 100.0):
        d = lev(r, 0.5) - lev(r, 0.0)
        f = lambda m: (-1) ** m * 2 ** (4 * m + 5) / factorial(m) * np.sqrt(2 / np.pi) * (r / 2) ** (m / 2 + 0.75) * np.exp(-np.sqrt(8 * r))
        print(f"    {r:6.0f}      {d[0]:+.4e}                            {f(0):+.4e}  {d[1]:+.4e}        {f(1):+.4e}")
    print("    (in units of E_C; with E_J = 15 GHz and E_C = 0.3 GHz, typical values we had from memory, the qubit is at "
          f"{np.diff(lev(50.0, 0.25))[0] * 0.3:.2f} GHz, uneven by {((lambda e: (e[2] - e[1]) - (e[1] - e[0]))(lev(50.0, 0.25))) * 300:.0f} MHz, "
          f"and a stray charge moves it by {abs((lev(50.0, 0.5) - lev(50.0, 0.0))[1]) * 0.3e6:.1f} kHz)")


def shapiro():
    """H68: a junction falls into step with a drive (Shapiro steps): H64's locking, read as a voltage.
    The phase of a junction with friction, phi' = i0 + i1 sin(W t) - sin(phi) (currents in units of the
    critical current); its mean rate of turning <phi'> is the voltage, 2 e V / hbar. Predictions: over
    whole stretches of the steady current i0 the mean rate sits exactly on n W (the phase turns n times
    per beat of the drive, whatever the current), and for a fast drive the n-th stretch is
    2 |J_n(i1 / W)| wide (Bessel; from memory). So a frequency fixes a voltage, V = n h f / 2e, which is
    how the volt is realised."""
    from scipy.special import jv
    from scipy import constants as C
    print(f"2e / h = {2 * C.e / C.h / 1e9:.4f} GHz per volt: 1 GHz makes steps {C.h / (2 * C.e) * 1e9 * 1e6:.4f} microvolts apart")
    for W, i1 in ((5.0, 5.0), (5.0, 10.0), (1.0, 1.0)):
        i0 = np.arange(0.0, 3.6 * W, 0.005 * W / 5 if W > 1 else 0.002)
        per = 2 * np.pi / W
        dt = per / 400
        f = lambda t, p: i0 + i1 * np.sin(W * t) - np.sin(p)
        p = np.zeros_like(i0)
        def advance(p, t0, periods):
            t = t0
            for _ in range(int(periods * 400)):
                k1 = f(t, p); k2 = f(t + dt / 2, p + dt / 2 * k1); k3 = f(t + dt / 2, p + dt / 2 * k2); k4 = f(t + dt, p + dt * k3)
                p = p + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4); t += dt
            return p
        p = advance(p, 0.0, 60)
        p2 = advance(p.copy(), 60 * per, 200)
        rate = (p2 - p) / (200 * per) / W
        print(f"drive frequency {W}, strength {i1} (i1 / W = {i1 / W:.1f}):")
        print("    step n   stretch of steady current on it   width measured   2 |J_n(i1 / W)|   largest departure of <phi'> / W from n on it")
        for nn in range(4):
            on = np.abs(rate - nn) < 2e-4
            if on.sum() < 2:
                print(f"    {nn}        none found"); continue
            width = (2 if nn == 0 else 1) * (i0[on].max() - i0[on].min())   # step 0 runs equally far to negative currents
            print(f"    {nn}        {i0[on].min():.3f} to {i0[on].max():.3f}                 {width:.3f}            {2 * abs(jv(nn, i1 / W)):.3f}             {np.max(np.abs(rate[on] - nn)):.1e}", flush=True)


def bell():
    """H69: the best documented strange property. Two spins made together in the state of total spin 0 are
    measured far apart, each along a direction chosen on the spot (a or a' on one side, b or b' on the
    other), results +-1. With E the average product of the two results, S = E(a,b) - E(a,b') + E(a',b)
    + E(a',b'). (a) If each pair carries any instructions made at the source (answers for both directions
    on each side, however clever), |S| <= 2: all 16 sets of instructions give exactly 2 (Lean
    chsh_instructions). (b) Quantum mechanics: E = -cos(a - b), from the state itself (4 x 4 matrices,
    no formula put in), and S = 2 sqrt 2 at the best angles. (c) Sampled pairs with the quantum
    probabilities, and with the most natural instruction model (a shared random direction; each side
    answers by the sign of its projection). Measured: 2.42 +- 0.20 with every loophole closed (Hensen
    and others 2015, arXiv:1508.05949, fetched)."""
    from itertools import product
    vals = [abs(a * b - a * b2 + a2 * b + a2 * b2) for a, a2, b, b2 in product((1, -1), repeat=4)]
    print(f"(a) all 16 sets of instructions: |S| = {sorted(set(vals))}")
    sx = np.array([[0, 1], [1, 0]], complex); sz = np.array([[1, 0], [0, -1]], complex)
    spin = lambda th: np.cos(th) * sz + np.sin(th) * sx
    psi = np.array([0, 1, -1, 0], complex) / np.sqrt(2)
    E = lambda a, b: np.real(psi.conj() @ np.kron(spin(a), spin(b)) @ psi)
    print("(b) angle between the directions   E from the state   -cos(angle)")
    for th in (0.0, np.pi / 8, np.pi / 4, np.pi / 2, 3 * np.pi / 4, np.pi):
        print(f"    {th:.4f}                         {E(0.3, 0.3 + th):+.6f}          {-np.cos(th):+.6f}")
    a, a2, b, b2 = 0.0, np.pi / 2, np.pi / 4, 3 * np.pi / 4
    S = E(a, b) - E(a, b2) + E(a2, b) + E(a2, b2)
    best = max(abs(E(0, y) - E(0, y2) + E(x2, y) + E(x2, y2)) for x2 in np.linspace(0, np.pi, 61) for y in np.linspace(0, np.pi, 61) for y2 in np.linspace(0, np.pi, 61))
    print(f"    S at a = 0, a' = 90, b = 45, b' = 135 degrees: {S:+.6f}; 2 sqrt 2 = {2 * np.sqrt(2):.6f}; largest |S| over a grid of all angles: {best:.6f}")
    rng = np.random.default_rng(37)
    N = 400000
    def sample_quantum(x, y):
        # joint probabilities of the four outcomes from the state: project on the eigenvectors of the two spins
        wa, va = np.linalg.eigh(spin(x)); wb, vb = np.linalg.eigh(spin(y))
        pr = np.array([[abs(np.kron(va[:, i], vb[:, j]).conj() @ psi) ** 2 for j in range(2)] for i in range(2)])
        k = rng.choice(4, N, p=pr.ravel() / pr.sum())
        return np.mean(wa[k // 2] * wb[k % 2])
    def sample_local(x, y):
        lam = rng.uniform(0, 2 * np.pi, N)
        return np.mean(np.sign(np.cos(x - lam)) * -np.sign(np.cos(y - lam)))
    for label, smp in (("quantum probabilities", sample_quantum), ("shared random direction", sample_local)):
        Es = [smp(a, b), smp(a, b2), smp(a2, b), smp(a2, b2)]
        print(f"(c) {N} pairs per setting, {label}: E = " + ", ".join(f"{e:+.4f}" for e in Es) + f"; |S| = {abs(Es[0] - Es[1] + Es[2] + Es[3]):.4f} +- {2 / np.sqrt(N) * 2:.4f}")


def far_apart():
    """H70: the push takes time to arrive. In H64 and H66 the swingers shared a plate or a point of the
    field and felt each other at once. Here swinging charges sit a distance d apart on a line of field,
    and each feels the other's light a time d / c late; one charge alone loses energy at the rate
    G = q^2 / 2. Predictions (derived here from x'' + w0^2 x = -(q^2 / 2) sum of v_i(t - distance)):
    (a) two charges in step lose energy at G (1 + cos kd), in opposite step at G (1 - cos kd): half a
    wavelength apart the roles of H66 are exchanged, and in step is the dark state; (b) a quarter
    wavelength apart, energy given to one goes over to the other and back (frequencies split by
    G sin kd): the other reaches at most exp(-pi/2) / 2 = 0.104 of it, at t = pi / (2 G); a whole number
    of half wavelengths apart, one charge set swinging leaves the pair with the share
    1 / (2 (1 + G d / 2)^2) for ever, and light standing between them; (c) four charges in step, evenly
    spaced (a weaker charge, so that the delays across the row matter less): rate at first
    G |sum of exp(i k x_j)|^2 / 4, that is 4 G a whole wavelength apart and nothing at a half or a
    quarter; (d) two charges each with its own drive (as the
    escapement of H64) settle in the state that sends out least: opposite step where cos kd > 0, in
    step where cos kd < 0."""
    q2, w0 = 0.02, 1.0
    G = q2 / 2
    dx = np.pi / 64
    dt, sq = 0.5 * dx, np.sqrt(q2)
    r = dt / dx
    mur = (dt - dx) / (dt + dx)
    def run(cells, amps, T, mu=0.0, every=40, sq=sq):
        cells = np.asarray(cells)
        n = int(cells.max() - cells.min()) + 600
        idx = cells - cells.min() + 300
        x = np.real(amps).astype(float); v = -w0 * np.imag(amps).astype(float)
        E = np.zeros(n); H = np.zeros(n - 1)
        ts, en, am = [], [], []
        for step in range(int(T / dt)):
            if step % every == 0:
                ts.append(step * dt); en.append(0.5 * (v * v + w0 * w0 * x * x)); am.append(x - 1j * v / w0)
            H -= r * (E[1:] - E[:-1])
            e0, e1, a0, a1 = E[1], E[-2], E[0], E[-1]
            v += dt * (-w0 * w0 * x + mu * (1 - x * x) * v + sq * E[idx])
            x += dt * v
            E[1:-1] -= r * (H[1:] - H[:-1])
            np.subtract.at(E, idx, r * sq * v)
            E[0] = e0 + mur * (E[1] - a0)
            E[-1] = e1 + mur * (E[-2] - a1)
        field = 0.5 * dx * (np.sum(E * E) + np.sum(H * H))
        return np.array(ts), np.array(en), np.array(am), field
    def rate(t, e, t0, t1):
        m = (t >= t0) & (t <= t1)
        return -np.polyfit(t[m], np.log(e[m]), 1)[0]
    print(f"(a) two charges, kd apart; rates in units of one charge's own rate G = {G}")
    print("    kd / pi   in step: measured   1 + cos kd     opposite step: measured   1 - cos kd")
    for half in (0, 1, 2, 3, 4):
        c = 32 * half
        out = []
        for sgn in (1, -1):
            pred = G * (1 + sgn * np.cos(np.pi * half / 2))
            t, e, _, _ = run([0, c], np.array([1, sgn], complex), 60 + min(300.0, 2.5 / max(pred, 1e-3)))
            out.append(rate(t, e.sum(1), 20 + c * dx, t[-1]) / G)
        print(f"    {half / 2:.1f}       {out[0]:+.4f}             {1 + np.cos(np.pi * half / 2):.4f}         {out[1]:+.4f}                    {1 - np.cos(np.pi * half / 2):.4f}", flush=True)
    t, e, _, _ = run([0, 32], np.array([1, 0], complex), 500.0, every=8)
    k = np.argmax(e[:, 1])
    print(f"(b) a quarter wavelength apart, one set swinging: the other reaches {e[k, 1] / e[0, 0]:.4f} of the energy at t = {t[k]:.1f}"
          f" (predicted {np.exp(-np.pi / 2) / 2:.4f} at {np.pi / (2 * G):.1f})")
    print("    half wavelengths apart   G d     share the charges keep   1 / (2 (1 + G d / 2)^2)   light standing between them   each charge's share")
    for halves in (1, 11, 41):
        d = halves * np.pi
        t, e, _, field = run([0, 64 * halves], np.array([1, 0], complex), 1500 + 45 * d)
        print(f"    {halves:3d}                      {G * d:.4f}  {e[-1].sum() / e[0, 0]:.4f}                   {0.5 / (1 + G * d / 2) ** 2:.4f}                    {field / e[0, 0]:.4f}"
              f"                        {e[-1, 0] / e[0, 0]:.4f}, {e[-1, 1] / e[0, 0]:.4f}", flush=True)
    Gc = 0.001
    print(f"(c) four charges in step, evenly spaced, each with the rate G = {Gc} alone:")
    print("    spacing kd / pi   rate at first / G   |sum exp(i k x)|^2 / 4   energy kept at t = 3000")
    for c in (128, 64, 32, 16):
        kx = np.arange(4) * c * dx
        t, e, _, _ = run(np.arange(4) * c, np.ones(4, complex), 3000.0, sq=np.sqrt(2 * Gc))
        span = 3 * c * dx
        print(f"    {c / 64:.2f}              {rate(t, e.sum(1), span + 5, span + 105) / Gc:+.3f}              {abs(np.exp(1j * kx).sum()) ** 2 / 4:.3f}"
              f"                   {e[-1].sum() / e[0].sum():.4f}", flush=True)
    rng = np.random.default_rng(41)
    print("(d) two charges each with its own drive:")
    print("    kd / pi   cos kd   phase difference at the end (degrees)   common frequency - 1   -+(G / 2) sin kd   power sent out / that of two alone   1 - |cos kd|")
    for eighth in range(9):
        c = 16 * eighth
        ph = rng.uniform(0, 2 * np.pi, 2)
        t, e, a, _ = run([0, c], 2 * np.exp(1j * ph), 4000.0, mu=0.05, every=20)
        late = t > 3200
        diff = np.angle(np.mean(a[late, 1] * np.conj(a[late, 0])))
        lock = abs(np.mean(np.exp(1j * np.angle(a[late, 1] * np.conj(a[late, 0])))))
        freq = np.polyfit(t[late], np.unwrap(np.angle(a[late, 0])), 1)[0]
        # power sent out = G |a1 + a2 exp(i kd)|^2-type sum over the two directions, against 2 G |a|^2
        A = a[late]
        kd = np.pi * eighth / 4
        out = np.mean(np.abs(A[:, 0] + A[:, 1] * np.exp(1j * kd)) ** 2 + np.abs(A[:, 0] + A[:, 1] * np.exp(-1j * kd)) ** 2) / (2 * np.mean(np.abs(A) ** 2) * 2)
        sign = 1 if abs(diff) < np.pi / 2 else -1                 # in step: +, opposite step: -
        print(f"    {eighth / 4:.2f}      {np.cos(kd):+.3f}   {abs(np.degrees(diff)):5.1f} (held to {lock:.3f})                  {freq - 1:+.5f}               {sign * G / 2 * np.sin(kd):+.5f}           {out:.3f}                                {1 - abs(np.cos(kd)):.3f}", flush=True)


def jump_is_a_swing():
    """H71: a quantum jump is a swing of the orbit. Hydrogen in a pure level has a charge cloud at rest
    and sends out nothing. In a mixture a |1s> + b |2p> the cloud's centre swings to and fro at the
    frequency (E_2p - E_1s) / hbar with the amplitude 2 a b d: the atom is one of the swinging charges
    of H66 for as long as the jump lasts. Predictions: (a) the swing, from the state on a grid;
    (b) the light that swinging charge sends out by Larmor's formula (2/3) alpha^3 <(d^2 z / dt^2)^2>,
    from memory, takes the upper share down at the rate A a^2 b^2 with A = (4/3) alpha^3 w^3 d^2: for a
    slightly excited atom (a^2 near 1) that is the measured decay rate 6.2648e8 per second (NIST ASD,
    fetched); (c) where the picture must fail: a fully excited atom (a = 0) does not swing and would
    never start; (d) the jump's frequency lies between the two orbits' rates of going round and
    becomes the rate of going round for large orbits."""
    from scipy.linalg import eigh_tridiagonal
    from scipy import constants as C
    h, R = 0.01, 60.0
    r = np.arange(1, int(R / h)) * h
    def level(l, k):
        w, v = eigh_tridiagonal(1 / h ** 2 + l * (l + 1) / (2 * r * r) - 1 / r, np.full(len(r) - 1, -0.5 / h ** 2), select="i", select_range=(k, k))
        u = v[:, 0] / np.sqrt(h)
        return w[0], u * np.sign(u[np.argmax(np.abs(u))])
    E1, u1 = level(0, 0)
    E2, u2 = level(1, 0)
    w = E2 - E1
    th = (np.arange(400) + 0.5) * np.pi / 400
    Y0, Y1 = np.full_like(th, 1 / np.sqrt(4 * np.pi)), np.sqrt(3 / (4 * np.pi)) * np.cos(th)
    def zmean(a, b, t):
        psi = a * np.exp(-1j * E1 * t) * np.outer(u1, Y0) + b * np.exp(-1j * E2 * t) * np.outer(u2, Y1)      # u = r R
        return 2 * np.pi * np.sum(np.abs(psi) ** 2 * np.outer(r, np.cos(th)) * np.sin(th)) * h * (np.pi / 400)
    d = zmean(np.sqrt(0.5), np.sqrt(0.5), 0.0)
    print(f"levels {E1:.5f} and {E2:.5f}; the jump's frequency {w:.5f} (3/8 = 0.375)")
    print(f"(a) equal mixture: the cloud's centre at t = 0, 1/4, 1/2 period: {d:+.4f}, {zmean(np.sqrt(0.5), np.sqrt(0.5), np.pi / (2 * w)):+.4f}, "
          f"{zmean(np.sqrt(0.5), np.sqrt(0.5), np.pi / w):+.4f} (128 sqrt 2 / 243 = {128 * np.sqrt(2) / 243:.4f}); pure 1s: {zmean(1, 0, 1.0):+.1e}; pure 2p: {zmean(0, 1, 1.0):+.1e}")
    alpha, tau0 = C.alpha, C.physical_constants["atomic unit of time"][0]
    mu = 1 / (1 + 1 / C.physical_constants["proton-electron mass ratio"][0])
    A = 4 / 3 * alpha ** 3 * w ** 3 * d ** 2
    print(f"(b) A = (4/3) alpha^3 w^3 d^2 = {A:.4e} atomic units = {A / tau0 * mu:.4e} per second with the nucleus's recoil (measured 6.2648e8); "
          f"the swing lasts {w / (2 * np.pi * A):.3g} turns")
    print("    lower share a^2   photons per time from Larmor / A   a^2 b^2")
    for a2 in (0.999, 0.9, 0.5, 0.1):
        a, b = np.sqrt(a2), np.sqrt(1 - a2)
        ts = np.linspace(0, 2 * np.pi / w, 201)[:-1]
        z = np.array([zmean(a, b, t) for t in ts])
        zk = np.fft.fft(z)
        acc = np.real(np.fft.ifft(-(2 * np.pi * np.fft.fftfreq(len(ts), ts[1] - ts[0])) ** 2 * zk))
        P = 2 / 3 * alpha ** 3 * np.mean(acc ** 2)
        print(f"    {a2:.3f}             {P / w / A:.5f}                            {a2 * (1 - a2):.5f}", flush=True)
    print("(c) time (in units of 1 / A) for the upper share to fall to half of what it was:")
    print("    upper share at the start   swing picture (d b^2 / dt = -A a^2 b^2)                           real atoms (exponential)")
    for b2 in (0.01, 0.5, 0.99, 0.999999, 1.0):
        if b2 == 1.0:
            print("    1.000000                   never                                                         0.693"); continue
        t_half = np.log((1 - b2 / 2) / (b2 / 2)) - np.log((1 - b2) / b2)       # from b^2(t) = 1 / (1 + ((1 - b0) / b0) exp(A t))
        print(f"    {b2:.6f}                   {t_half:.3f}                                                         0.693")
    print("(d) jump n+1 -> n:  n   its frequency x n^3   upper orbit's rate of going round x n^3   lower orbit's")
    for n in (1, 2, 5, 10, 100, 1000):
        print(f"                    {n:5d}   {0.5 * (1 / n ** 2 - 1 / (n + 1) ** 2) * n ** 3:.4f}             {n ** 3 / (n + 1) ** 3:.4f}                                  1.0000")


def pulses_in_step():
    """H72: pulses that hit or miss a turning spin. A spin turns about a field at the rate w and forgets
    its direction in the time tau. Pulses arrive every T, each adding one unit of spin along the same
    direction. Predictions: (a) the spin built up is 1 / |1 - exp((-1/tau + i w) T)|: pulses arriving
    after a whole number of turns add up (to 1 / (1 - exp(-T / tau))), pulses arriving half a turn late
    cancel (1 / (1 + exp(-T / tau))) (resonant spin amplification); (b) pulses of random sign, as an
    ordinary current carries (as many spins up as down), build up the same whatever the timing:
    1 / sqrt(1 - exp(-2 T / tau)); (c) a memory in the timing: many spins turning at slightly different
    rates run out of step in a time about 1, and what two pulses at t = 0 and t = 3 wrote seems gone;
    a flip of all the spins at t = 20 brings both back, in the opposite order, at t = 37 and t = 40
    (spin echo; for small pulses the heights are the pulses' sizes times exp(-t / T2))."""
    tau, w = 1.0, 2 * np.pi * 5
    def factor(T):                                                 # one unit of spin carried over the time T (Runge-Kutta)
        s, n = 1 + 0j, 2000
        f = lambda s_: (1j * w - 1 / tau) * s_
        dt = T / n
        for _ in range(n):
            k1 = f(s); k2 = f(s + dt / 2 * k1); k3 = f(s + dt / 2 * k2); k4 = f(s + dt * k3)
            s += dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        return s
    rng = np.random.default_rng(43)
    print("turns between pulses   (a) spin built up, same sign   formula    (b) random sign (rms)   formula")
    for turns in (2.0, 2.125, 2.25, 2.5, 2.75, 3.0):
        T = turns * 2 * np.pi / w
        f = factor(T)
        s = 0j
        for _ in range(80):
            s = f * s + 1
        signs = rng.choice((-1.0, 1.0), 20000)
        s2, acc = 0j, []
        for sg in signs:
            s2 = f * s2 + sg
            acc.append(abs(s2) ** 2)
        print(f"{turns:5.3f}                  {abs(s):.4f}                         {1 / abs(1 - np.exp((-1 / tau + 1j * w) * T)):.4f}     {np.sqrt(np.mean(acc[100:])):.4f}                  {1 / np.sqrt(1 - np.exp(-2 * T / tau)):.4f}")
    N, T2 = 20000, 200.0
    dw = rng.normal(0, 1, N)
    print("(c) time   signal |mean spin|   expected")
    S = np.zeros(N, complex)
    events = {0.0: ("write", 1.0), 3.0: ("write", 0.5), 20.0: ("flip", 0)}
    def expected(t):                                               # each pulse's spins are in step again at 40 - (its time), for a time about 1
        out = 0.0
        for tk, size in ((0.0, 1.0), (3.0, 0.5)):
            if t >= tk:
                out += size * np.exp(-(t - (tk if t < 20 else 40 - tk)) ** 2 / 2 - (t - tk) / T2)
        return out
    expect = {tt: expected(tt) for tt in (0.5, 2.9, 3.0, 10.0, 19.9, 30.0, 37.0, 38.5, 40.0, 45.0)}
    t, dt = 0.0, 0.01
    for step in range(4501):
        t = round(step * dt, 2)
        if t in events:
            kind, size = events[t]
            S = S + size if kind == "write" else np.conj(S)
        if t in expect:
            print(f"    {t:5.1f}  {abs(S.mean()):.4f}             {expect[t]:.4f}" + ("   (the second pulse returns first)" if t == 37.0 else "   (then the first)" if t == 40.0 else ""))
        S = S * np.exp((1j * dw - 1 / T2) * dt)


def pairing_gap():
    """H73: the gap of a superconductor from one equation. Electrons within w_D of the Fermi level
    attract each other with the strength lam; a gap D opens when
    1 / lam = integral_0^w_D tanh(sqrt(x^2 + D^2) / 2T) / sqrt(x^2 + D^2) dx has a solution.
    Predictions: the gap at T = 0 and the temperature T_c at which it closes both depend steeply on
    lam (as exp(-1 / lam)), but their ratio 2 D(0) / T_c does not: it goes to 2 pi / e^gamma = 3.528
    for weak attraction; near T_c the gap closes as 3.06 T_c sqrt(1 - T / T_c) (the two numbers as
    Wikipedia's BCS article gives them, fetched: 1.764 and 3.06)."""
    from scipy.integrate import quad
    from scipy.optimize import brentq
    wD = 1.0
    def rhs(D, T):
        f = lambda x: np.tanh(np.sqrt(x * x + D * D) / (2 * T)) / np.sqrt(x * x + D * D) if T > 0 else 1 / np.sqrt(x * x + D * D)
        pts = [p for p in (D, 2 * T, 10 * T, 10 * D) if 0 < p < wD]
        return quad(f, 0, wD, points=sorted(pts) or None, limit=400)[0]
    print(f"2 pi / e^gamma = {2 * np.pi / np.exp(np.euler_gamma):.4f}")
    print("attraction lam   gap at T = 0 / w_D   T_c / w_D     2 gap / T_c   gap(T_c / 2) / gap(0)   gap(0.98 T_c) / (T_c sqrt(1 - T / T_c))")
    for lam in (1.0, 0.5, 0.3, 0.2, 0.15):
        D0 = brentq(lambda D: rhs(D, 0.0) - 1 / lam, 1e-12, 5.0)
        Tc = brentq(lambda T: rhs(1e-12, T) - 1 / lam, 1e-9, 5.0)
        gap = lambda T: brentq(lambda D: rhs(D, T) - 1 / lam, 1e-10, 2 * D0)
        print(f"{lam:5.2f}            {D0:.4e}           {Tc:.4e}    {2 * D0 / Tc:.4f}        {gap(Tc / 2) / D0:.4f}                  {gap(0.98 * Tc) / (Tc * np.sqrt(0.02)):.4f}", flush=True)


def pairs_on_a_ring():
    """H74: the flux quantum is h / 2e because the carriers are pairs. Two electrons (one of each spin)
    on a ring of L sites threaded by a flux F (in units of h / e; each hop gets the phase 2 pi F / L),
    attracting each other by U when on the same site; ground-state energy E(F) by exact
    diagonalisation. Predictions: without attraction E(F) repeats only with period 1 (E(1/2) is its
    highest point); with attraction the two move as one object of charge 2e, and E(F) repeats with
    period 1/2: the ratio (E(1/2) - E(0)) / (E(1/4) - E(0)) falls from 4 (free) to 0 as the pair
    becomes smaller than the ring (size about 1 / asinh(U / 4))."""
    L = 16
    def E0(F, U):
        ph = np.exp(2j * np.pi * F / L)
        h1 = np.zeros((L, L), complex)
        for i in range(L):
            h1[(i + 1) % L, i] = -ph; h1[i, (i + 1) % L] = -np.conj(ph)
        H = np.kron(h1, np.eye(L)) + np.kron(np.eye(L), h1)
        H[np.arange(L) * L + np.arange(L), np.arange(L) * L + np.arange(L)] -= U
        return np.linalg.eigvalsh(H)[0]
    print(f"ring of {L} sites")
    print("attraction U   pair size 1 / asinh(U / 4)   E(0)       E(1/4) - E(0)   E(1/2) - E(0)   ratio   (free: 4, a pair: 0)")
    for U in (0.0, 0.5, 1.0, 2.0, 4.0, 8.0):
        e0, e4, e2 = E0(0, U), E0(0.25, U), E0(0.5, U)
        size = "endless" if U == 0 else f"{1 / np.arcsinh(U / 4):.2f}"
        print(f"{U:4.1f}           {size:>7s}                    {e0:+.5f}   {e4 - e0:.3e}       {e2 - e0:.3e}       {(e2 - e0) / (e4 - e0):.4f}", flush=True)
    U = 4.0
    print(f"E(F) - E(0) for U = {U}, times 1000: " + "  ".join(f"{1e3 * (E0(F, U) - E0(0, U)):.3f}" for F in np.arange(0, 1.01, 0.125)))
    print("the same for U = 0, times 1000:      " + "  ".join(f"{1e3 * (E0(F, 0) - E0(0, 0)):.3f}" for F in np.arange(0, 1.01, 0.125)))


def grover():
    """H75: what a quantum computer gains, as a rotation. One marked item among N. Each step (flip the
    sign of the marked amplitude, then reflect all amplitudes about their mean) turns the state by the
    angle 2 th towards the marked item, sin th = 1 / sqrt N: after k steps the chance of finding it is
    sin((2k + 1) th)^2. Predictions: it peaks near 1 after (pi / 4) sqrt N steps, against N / 2 looks
    on average for a search that checks one item at a time; and carrying on past the peak undoes it."""
    print("items N    steps to the peak   (pi / 4) sqrt N   chance there   formula    chance after twice as many steps   looks needed one at a time")
    for n in (4, 8, 12, 16, 20):
        N = 2 ** n
        amp = np.full(N, 1 / np.sqrt(N))
        th = np.arcsin(1 / np.sqrt(N))
        k = int(round(np.pi / (4 * th) - 0.5))
        marked = N // 3
        best = None
        for step in range(1, 2 * k + 1):
            amp[marked] *= -1
            amp = 2 * amp.mean() - amp
            if step == k:
                best = amp[marked] ** 2
        print(f"{N:8d}   {k:5d}               {np.pi / 4 * np.sqrt(N):8.1f}          {best:.6f}       {np.sin((2 * k + 1) * th) ** 2:.6f}   {amp[marked] ** 2:.6f}                           {N / 2:.0f}", flush=True)


def ghz():
    """H76: Bell without statistics. Three spins in the state (|000> + |111>) / sqrt 2, far apart; on
    each, either X or Y is measured. Quantum mechanics: the products X Y Y, Y X Y and Y Y X are each -1
    with certainty, and X X X is +1 with certainty. Instructions (an answer +-1 for X and for Y on each
    spin) that give the first three must give X X X = (-1)^3 = -1, since each Y answer enters twice
    (Lean ghz_instructions): wrong in every single run, not on average."""
    from itertools import product
    X = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]])
    psi = np.zeros(8, complex); psi[0] = psi[7] = 1 / np.sqrt(2)
    k3 = lambda a, b, c: np.kron(np.kron(a, b), c)
    for name, op in (("X Y Y", k3(X, Y, Y)), ("Y X Y", k3(Y, X, Y)), ("Y Y X", k3(Y, Y, X)), ("X X X", k3(X, X, X))):
        mean = np.real(psi.conj() @ op @ psi)
        spread = np.real(psi.conj() @ op @ op @ psi) - mean ** 2
        print(f"{name}: mean {mean:+.6f}, spread {spread:.1e}")
    ok = [(x, y) for x in product((1, -1), repeat=3) for y in product((1, -1), repeat=3)
          if x[0] * y[1] * y[2] == -1 and y[0] * x[1] * y[2] == -1 and y[0] * y[1] * x[2] == -1]
    print(f"sets of instructions (of 64) that give the first three: {len(ok)}; their X X X: {sorted(set(x[0] * x[1] * x[2] for x, y in ok))}; "
          f"sets that give all four: {sum(1 for x, y in ok if x[0] * x[1] * x[2] == 1)}")
    rng = np.random.default_rng(47)
    # sampled runs: measure each spin in the chosen basis, from the state
    def sample(ops, runs=20000):
        vecs = [np.linalg.eigh(o) for o in ops]
        outs = list(product((0, 1), repeat=3))
        pr = np.array([abs(k3(*[vecs[i][1][:, o[i]] for i in range(3)]).reshape(8).conj() @ psi) ** 2 for o in outs])
        pick = rng.choice(8, runs, p=pr / pr.sum())
        prods = np.array([np.prod([vecs[i][0][o[i]] for i in range(3)]) for o in outs])[pick]
        return np.mean(prods), np.mean(np.array([vecs[0][0][outs[p_][0]] for p_ in pick]))
    for name, ops in (("X Y Y", (X, Y, Y)), ("X X X", (X, X, X))):
        m, single = sample(ops)
        print(f"20000 sampled runs of {name}: product always {m:+.4f}; one spin's own result averages {single:+.4f}")


def two_turns():
    """H77: a spin turned once round is not back. A beam is split in two; in one arm the spin is turned
    by the angle th about an axis; the arms are joined again. Predictions: the direction of the spin
    (the three means of the Pauli matrices) is back after one turn, th = 2 pi, but the state has changed
    sign, so the brightness at the exit, |1 + <before|after>|^2 / 4, is (1 + cos(th / 2)) / 2: dark after
    one turn, back only after two. For a spin 1 the same brightness repeats after one turn. (Measured
    with neutrons in 1975 by two groups; from memory, not fetched.)"""
    from scipy.linalg import expm
    sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.array([[1, 0], [0, -1]], complex)
    axis = np.array([0.36, 0.48, 0.8])                              # any axis
    gen = 0.5 * (axis[0] * sx + axis[1] * sy + axis[2] * sz)
    psi = np.array([np.cos(0.4), np.exp(0.7j) * np.sin(0.4)])     # any spin
    J = np.sqrt(0.5) * np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]], complex), np.sqrt(0.5) * np.array([[0, -1j, 0], [1j, 0, -1j], [0, 1j, 0]]), np.diag([1.0, 0, -1]).astype(complex)
    gen1 = axis[0] * J[0] + axis[1] * J[1] + axis[2] * J[2]
    chi = np.array([0.5, 0.5 + 0.5j, 0.5])
    print("turn / 2 pi   spin 1/2 (any spin, any axis): direction changed by   brightness   spin 1: brightness")
    for turns in (0.0, 0.25, 0.5, 1.0, 1.5, 2.0):
        th = 2 * np.pi * turns
        out = expm(-1j * th * gen) @ psi
        vec = lambda s: np.real(np.array([s.conj() @ m @ s for m in (sx, sy, sz)]))
        out1 = expm(-1j * th * gen1) @ chi
        print(f"{turns:4.2f}          {np.linalg.norm(vec(out) - vec(psi)):.2e}                                            {abs(1 + psi.conj() @ out) ** 2 / 4:.6f}     {abs(1 + chi.conj() @ out1) ** 2 / 4:.6f}")
    up = np.linalg.eigh(gen)[1][:, 1]                               # a spin along the axis: only its sign-carrying phase changes
    print("spin along the axis:  turn / 2 pi   brightness   (1 + cos(th / 2)) / 2")
    for turns in (0.0, 0.25, 0.5, 1.0, 1.5, 2.0):
        th = 2 * np.pi * turns
        print(f"                      {turns:4.2f}          {abs(1 + up.conj() @ expm(-1j * th * gen) @ up) ** 2 / 4:.6f}     {(1 + np.cos(th / 2)) / 2:.6f}")


def aharonov_bohm():
    """H78: a field the electron never touches. A ring of 40 sites with a wire attached at each of two
    opposite sites; a flux F (in units of h / e) threads the hole. On the ring itself there is no field:
    the flux enters only as the phases of the hops, and those can be put anywhere. Predictions: the share
    of electrons that gets through depends on F although no force acts anywhere on the path; it depends
    only on the total phase round the ring, not on where the phases are put; it repeats with period 1,
    and with equal arms nothing gets through at F = 1/2."""
    L = 40
    def through(F, E, spread):
        h = np.zeros((L, L), complex)
        phases = np.full(L, 2 * np.pi * F / L) if spread else np.concatenate([[2 * np.pi * F], np.zeros(L - 1)])
        for i in range(L):
            h[(i + 1) % L, i] = -np.exp(1j * phases[i]); h[i, (i + 1) % L] = -np.exp(-1j * phases[i])
        sig = E / 2 - 1j * np.sqrt(1 - E * E / 4)                    # an endless wire of hopping 1, seen from its end
        a, b = 5, 5 + L // 2
        heff = h.copy(); heff[a, a] += sig; heff[b, b] += sig
        G = np.linalg.inv(E * np.eye(L) - heff)
        gam = -2 * sig.imag
        return gam * gam * abs(G[b, a]) ** 2
    for E in (0.3, -1.1):
        print(f"energy {E}:  flux    through (phases spread evenly)   through (all the phase on one hop)   difference")
        for F in (0.0, 0.125, 0.25, 0.375, 0.5, 0.75, 1.0, 1.25):
            t1, t2 = through(F, E, True), through(F, E, False)
            print(f"              {F:5.3f}   {t1:.6f}                         {t2:.6f}                             {abs(t1 - t2):.1e}")


def casimir():
    """H79: fewer modes fit between two walls. A chain of masses and springs (wave speed 1, spacing 1)
    2000 long with fixed ends, and one more mass held fixed at the distance d from one end. Every mode
    has the zero-point energy w / 2. Predictions: the total zero-point energy depends on d as
    -pi / (24 d) - pi / (24 (L - d)) besides a part that does not change when the wall moves, so the wall
    is pulled towards the nearer end with the force pi / 24 (1 / d^2 - 1 / (L - d)^2): an attraction
    out of nothing but the counting of modes. (For real plates: pi^2 hbar c / (240 d^4) per area, from
    memory.)"""
    from scipy.linalg import eigvalsh_tridiagonal
    from scipy import constants as C
    Ltot = 2000
    def zero_point(n):                                              # n free masses between two fixed ones
        return 0.5 * np.sum(np.sqrt(eigvalsh_tridiagonal(np.full(n, 2.0), np.full(n - 1, -1.0)))) if n > 0 else 0.0
    E = lambda d: zero_point(d - 1) + zero_point(Ltot - d - 1)
    print("distance d   force on the wall (from the energies)   -pi / 24 (1 / d^2 - 1 / (L - d)^2)   ratio")
    for d in (5, 10, 20, 50, 100, 300):
        f = -(E(d + 1) - E(d - 1)) / 2
        pred = -np.pi / 24 * (1 / d ** 2 - 1 / (Ltot - d) ** 2)
        print(f"{d:5d}        {f:+.6e}                           {pred:+.6e}                        {f / pred:.4f}", flush=True)
    n = 400
    e = zero_point(n - 1)
    print(f"one stretch of length {n}: energy {e:.6f} = 2 d / pi - 1/2 {2 * n / np.pi - 0.5:+.6f} and a rest {e - 2 * n / np.pi + 0.5:+.3e} (-pi / (24 d) = {-np.pi / (24 * n):+.3e})")
    for d in (1e-6, 1e-7):
        print(f"real plates {d * 1e9:.0f} nm apart: pi^2 hbar c / (240 d^4) = {np.pi ** 2 * C.hbar * C.c / (240 * d ** 4):.3g} pascal")


def qubit_limits():
    """H80: what limits the qubit of H67. (a) Loss of phase from a stray charge that takes any value
    from run to run: the qubit's frequency is w + (e / 2) cos(2 pi n_g), e its swing with the charge, so
    a superposition's phase averaged over runs fades as |J_0(e t / 2)| (Bessel): not exponentially, and
    with a time that grows exponentially with sqrt(E_J / E_C) as e falls. (b) The price: the levels'
    unevenness a (about -E_C) sets how fast the qubit can be flipped without spilling into the third
    level. A flip in the time T needs the drive W = pi / T; prediction: the spill is at most of the
    order (W / a)^2 / 2 and so falls as 1 / T^2."""
    from scipy.linalg import eigh_tridiagonal, expm
    from scipy.special import j0
    from scipy.optimize import brentq
    nmax = 40
    n = np.arange(-nmax, nmax + 1)
    lev = lambda EJ, ng: eigh_tridiagonal(4.0 * (n - ng) ** 2, np.full(len(n) - 1, -EJ / 2), select="i", select_range=(0, 2))[0]
    xe = brentq(lambda x: j0(x) - np.exp(-1), 0.1, 2.4)
    EC = 0.3                                                       # GHz, a typical value from memory
    print("(a) E_J / E_C   swing e of the qubit's frequency (E_C)   contrast at e t / 2 = 1, 2.405, 4: measured   |J_0|                   time to 1/e with E_C = 0.3 GHz")
    for r in (5.0, 10.0, 20.0, 35.0, 50.0, 80.0):
        ngs = (np.arange(600) + 0.5) / 600
        w01 = np.array([np.diff(lev(r, g))[0] for g in ngs])
        e = w01.max() - w01.min()
        cs = [abs(np.mean(np.exp(1j * (w01 - w01.mean()) * x / (e / 2)))) for x in (1.0, 2.405, 4.0)]
        t = xe / (e / 2) / (2 * np.pi * EC)                         # nanoseconds
        print(f"    {r:5.0f}       {e:.4e}                             {cs[0]:.4f}, {cs[1]:.4f}, {cs[2]:.4f}                      {abs(j0(1.0)):.4f}, {abs(j0(2.405)):.4f}, {abs(j0(4.0)):.4f}   "
              + (f"{t:.3g} ns" if t < 1e3 else f"{t / 1e3:.3g} microseconds" if t < 1e6 else f"{t / 1e6:.3g} ms" if t < 1e9 else f"{t / 1e9:.3g} s"), flush=True)
    e3 = lev(50.0, 0.25)
    a = (e3[2] - e3[1]) - (e3[1] - e3[0])                           # in E_C
    a_rad = 2 * np.pi * EC * a                                      # rad per ns
    print(f"(b) E_J / E_C = 50: unevenness {a:.4f} E_C = {a * EC * 1e3:.0f} MHz")
    print("    flip time (ns)   left in level 0   reached level 1   spilled into level 2   (W / a)^2 / 2")
    for T in (1.0, 2.0, 5.0, 10.0, 20.0, 50.0):
        W = np.pi / T
        H = np.array([[0, W / 2, 0], [W / 2, 0, np.sqrt(2) * W / 2], [0, np.sqrt(2) * W / 2, a_rad]], complex)
        psi = expm(-1j * H * T) @ np.array([1, 0, 0], complex)
        print(f"    {T:5.1f}            {abs(psi[0]) ** 2:.5f}           {abs(psi[1]) ** 2:.5f}           {abs(psi[2]) ** 2:.2e}               {(W / a_rad) ** 2 / 2:.2e}")


def two_alike():
    """H81: being in step for particles. (a) Two particles arrive at a half-silvered mirror, one from
    each side, in wave packets displaced by a delay. Predictions: two identical bosons leave apart with
    the chance (1 - v) / 2, v = |overlap of the two packets|^2: with full overlap they always leave
    together (Hong, Ou and Mandel's dip); two fermions (1 + v) / 2: never together; particles that can
    be told apart 1/2. (b) Light from N swingers with random phases: the chance of two photons at once,
    against that of independent arrivals, is <I^2> / <I>^2 = 2 - 1/N; in step it is 1."""
    t = np.linspace(-12, 12, 241)
    dt = t[1] - t[0]
    pk = lambda d: np.exp(-(t - d) ** 2 / 4) / (2 * np.pi) ** 0.25
    B = np.array([[1, 1], [1, -1]]) / np.sqrt(2)                    # the mirror, acting on the two sides
    print("(a) delay   overlap squared v   leave apart: bosons   (1 - v) / 2   fermions   (1 + v) / 2   told apart")
    for d in (0.0, 0.5, 1.0, 2.0, 4.0, 8.0):
        f, g = pk(0.0) * np.sqrt(dt), pk(d) * np.sqrt(dt)
        v = (f @ g) ** 2
        res = []
        for sign in (1, -1, 0):
            # amplitude A[side1, time1, side2, time2]; particle from side 0 in f, from side 1 in g
            A = np.zeros((2, len(t), 2, len(t)))
            A[0, :, 1, :] = np.outer(f, g)
            if sign:
                A[1, :, 0, :] += sign * np.outer(g, f)
                A /= np.sqrt(np.sum(A * A))
            A = np.einsum("ap,ptqu,bq->atbu", B, A, B)
            res.append(np.sum(A[0, :, 1, :] ** 2) + np.sum(A[1, :, 0, :] ** 2))
        print(f"    {d:3.1f}     {v:.4f}              {res[0]:.4f}                {(1 - v) / 2:.4f}        {res[1]:.4f}     {(1 + v) / 2:.4f}        {res[2]:.4f}")
    rng = np.random.default_rng(53)
    print("(b) swingers N   <I^2> / <I>^2, random phases   2 - 1/N   in step")
    for N in (1, 2, 5, 20, 100):
        ph = rng.uniform(0, 2 * np.pi, (200000, N))
        I = np.abs(np.exp(1j * ph).sum(1)) ** 2
        print(f"    {N:4d}         {np.mean(I * I) / np.mean(I) ** 2:.4f}                         {2 - 1 / N:.4f}    {1.0:.4f}")


def plate_memory():
    """H82: what a plate can remember. (a) A magnetic plate: the spins of H65 below T_c, all pointing
    down. A pulse of field h upwards for 20 sweeps, then nothing for 1000 sweeps, then a look.
    Predictions: a weak pulse leaves the plate as it was and a strong one turns it for good (a bit is
    written, with a threshold in the pulse); above T_c whatever the pulse did is gone afterwards.
    (b) A plate that is not magnetic keeps only its currents: after a field is switched off, the field
    inside a slab of thickness L dies as exp(-t / tau) with tau = mu_0 sigma L^2 / pi^2; for copper
    (sigma = 5.96e7 S/m, Wikipedia's table, fetched) that is milliseconds for centimetres."""
    from scipy import constants as C
    L = 64
    rng = np.random.default_rng(59)
    ii, jj = np.indices((L, L))
    masks = [(ii + jj) % 2 == 0, (ii + jj) % 2 == 1]
    def sweep(sp, T, h, count):
        for _ in range(count):
            for mk in masks:
                nb = np.roll(sp, 1, 0) + np.roll(sp, -1, 0) + np.roll(sp, 1, 1) + np.roll(sp, -1, 1)
                flip = mk & (rng.random((L, L)) < np.exp(-2 * sp * (nb + h) / T))
                sp[flip] *= -1
        return sp
    print("(a) temperature   pulse h   magnetisation before   right after the pulse   1000 sweeps later   a second, opposite pulse of the same size, then 1000 sweeps")
    for T in (1.5, 3.0):
        for h in (0.25, 0.5, 1.0, 2.0):
            sp = -np.ones((L, L))
            sp = sweep(sp, T, 0.0, 300)
            m0 = sp.mean()
            sp = sweep(sp, T, h, 20); m1 = sp.mean()
            sp = sweep(sp, T, 0.0, 1000); m2 = sp.mean()
            sp = sweep(sp, T, -h, 20); sp = sweep(sp, T, 0.0, 1000); m3 = sp.mean()
            print(f"    {T:.1f}           {h:4.2f}      {m0:+.3f}                 {m1:+.3f}                  {m2:+.3f}              {m3:+.3f}", flush=True)
    sigma = 5.96e7
    n = 400
    lam = np.linalg.eigvalsh(2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1))[0] * (n + 1) ** 2   # slowest mode of d^2/dx^2 on a slab of thickness 1, field zero at the faces
    print(f"(b) slowest mode of the field in a slab: decay rate x mu_0 sigma L^2 = {lam:.4f} (pi^2 = {np.pi ** 2:.4f})")
    for Lm in (1e-3, 1e-2, 1e-1):
        print(f"    copper, {Lm * 1e3:5.0f} mm thick: tau = {C.mu_0 * sigma * Lm ** 2 / lam * 1e3:.4g} ms")


def atom_and_field():
    """H83: the atom that does not swing still decays. H71's swing picture gives no light from a fully
    excited atom. Here the atom (two levels) and the field (4001 modes, evenly spaced by dw, each coupled
    with the strength g) are treated as one thing: the states 'atom up, no light' and 'atom down, one
    quantum in mode k'. Predictions: the upper share falls as exp(-G t) with G = 2 pi g^2 / dw from
    (almost) the first moment, whatever the share at the start, also from 1; the atom's swing (its
    dipole, the product of the amplitudes of down and up) is |a b| exp(-G t / 2) and so is nothing at
    all for a fully excited atom, all the way down; the light comes out with a line of the width G; and
    at the very start, for times short against 1 / (the width of the band of modes), the fall is
    quadratic (H28)."""
    N, dw, G = 4001, 0.002, 0.1
    g = np.sqrt(G * dw / (2 * np.pi))
    wk = (np.arange(N) - N // 2) * dw
    H = np.zeros((N + 1, N + 1))
    H[np.arange(1, N + 1), np.arange(1, N + 1)] = wk
    H[0, 1:] = g; H[1:, 0] = g
    w, V = np.linalg.eigh(H)
    amp = lambda t: V @ (np.exp(-1j * w * t) * V[0])               # amplitudes at time t, starting with the atom up
    print(f"G = 2 pi g^2 / dw = {G}; the band of modes is {N * dw:.1f} wide")
    print("time     upper share (start 1)   exp(-G t)    swing for a start a^2 = b^2 = 1/2   exp(-G t / 2) / 2   swing for a start b^2 = 1")
    for t in (0.5, 2.0, 5.0, 10.0, 20.0, 40.0):
        c = amp(t)[0]
        print(f"{t:5.1f}    {abs(c) ** 2:.5f}                 {np.exp(-G * t):.5f}      {0.5 * abs(c):.5f}                             {0.5 * np.exp(-G * t / 2):.5f}             0")
    print("time for the upper share to halve:  start share 0.01, 0.5, 1: " + ", ".join(
        f"{np.interp(0.5, [1 - abs(amp(t)[0]) ** 2 for t in np.linspace(0, 12, 241)], np.linspace(0, 12, 241)):.3f}" for _ in range(3))
          + f"  (the share is b^2 |c(t)|^2 with one c(t) for every start; ln 2 / G = {np.log(2) / G:.3f}; swing picture: 6.98, 10.99, never)")
    print("the very start:  time    1 - upper share   G t        g^2 N t^2 (quadratic)")
    for t in (0.01, 0.03, 0.1, 0.3, 1.0):
        print(f"                 {t:4.2f}    {1 - abs(amp(t)[0]) ** 2:.3e}         {G * t:.3e}  {g * g * N * t * t:.3e}")
    c = amp(100.0)
    p = np.abs(c[1:]) ** 2
    half = wk[p > p.max() / 2]
    print(f"at t = 100: upper share {abs(c[0]) ** 2:.1e}; the light's line is {half.max() - half.min() + dw:.4f} wide at half height (G = {G}); light in all modes {p.sum():.5f}")


def localisation_length():
    """H84: how far a wave gets in a disordered chain (H44, with numbers). A chain with hops 1 and site
    energies drawn evenly from -W/2 to W/2. Every state dies away as exp(-n / xi). Prediction (from
    memory): 1 / xi = W^2 / (24 (4 - E^2)) for weak disorder, except at the middle of the band, E = 0,
    where that rule is known to be 9 % off (xi = 105 / W^2 instead of 96 / W^2)."""
    rng = np.random.default_rng(61)
    chains, steps = 400, 20000
    print("disorder W   energy E   xi measured   24 (4 - E^2) / W^2   ratio")
    for W in (0.5, 1.0, 2.0):
        for E in (0.0, 0.5, 1.0, 1.8):
            a, b = np.ones(chains), rng.normal(size=chains)
            growth = np.zeros(chains)
            for step in range(steps):
                a, b = b, (E - rng.uniform(-W / 2, W / 2, chains)) * b - a
                if step % 20 == 19:
                    s = np.sqrt(a * a + b * b)
                    growth += np.log(s); a /= s; b /= s
            lam = growth / steps
            xi, err = 1 / lam.mean(), lam.std() / np.sqrt(chains) / lam.mean() ** 2
            pred = 24 * (4 - E * E) / W ** 2
            print(f"{W:4.1f}         {E:3.1f}        {xi:8.2f} +- {err:.2f}   {pred:8.2f}             {xi / pred:.3f}", flush=True)


def hall_plateau():
    """H85: an exactness from winding. Electrons hopping on a square lattice with the flux p / q of a
    quantum through each square; the band splits into q bands. The Hall conductance of a filled band,
    in units of e^2 / h, is the number of times the band's state winds as the wave vector goes over all
    its values (computed here from the eigenvectors on a grid, with no formula for the answer).
    Predictions: it is a whole number to the accuracy of the arithmetic; the numbers for r filled bands
    are the t that solves r = q s + p t with |t| <= q / 2 (from memory); and they do not move when the
    lattice is spoiled by an uneven potential, as long as the bands stay apart. (Measured plateaus agree
    with h / e^2 to parts in a thousand million; from memory.)"""
    from scipy import constants as C
    def cherns(p, q, pot=None, nk=24):
        pot = np.zeros(q) if pot is None else pot
        def vecs(kx, ky):
            H = np.zeros((q, q), complex)
            for m in range(q):
                H[m, m] = -2 * np.cos(ky + 2 * np.pi * p * m / q) + pot[m]
                H[m, (m + 1) % q] += -1.0 if m < q - 1 else -np.exp(1j * kx * q)
                H[(m + 1) % q, m] += -1.0 if m < q - 1 else -np.exp(-1j * kx * q)
            return np.linalg.eigh(H)
        kxs, kys = np.arange(nk) * 2 * np.pi / (q * nk), np.arange(nk) * 2 * np.pi / nk
        V = np.array([[vecs(kx, ky)[1] for ky in kys] for kx in kxs])        # [ix, iy, component, band]
        gap = min(np.min(np.diff(vecs(kx, ky)[0])) for kx in kxs[::4] for ky in kys[::4])
        out = []
        for b in range(q):
            u = V[:, :, :, b]
            ux = np.einsum("xyc,xyc->xy", u.conj(), np.roll(u, -1, 0))
            uy = np.einsum("xyc,xyc->xy", u.conj(), np.roll(u, -1, 1))
            F = np.angle(ux * np.roll(uy, -1, 0) * np.conj(np.roll(ux, -1, 1)) * np.conj(uy))
            out.append(F.sum() / (2 * np.pi))
        return np.array(out), gap
    def dioph(p, q, r):
        return [t for t in range(-(q // 2), q // 2 + 1) if (r - p * t) % q == 0][0]
    rng = np.random.default_rng(67)
    print("flux p/q   winding of each band                          sum over r filled bands               t from r = q s + p t (up to one overall sign)   smallest gap")
    for p, q in ((1, 3), (1, 5), (2, 5), (1, 7)):
        for pot, label in ((None, ""), (0.2 * rng.normal(size=q), " with an uneven potential")):
            c, gap = cherns(p, q, pot)
            cum = np.cumsum(c)[:-1]
            print(f"{p}/{q}{label:26s} " + " ".join(f"{v:+.6f}" for v in c) + "   " + " ".join(f"{v:+.4f}" for v in cum)
                  + "   " + " ".join(f"{dioph(p, q, r):+d}" for r in range(1, q)) + f"   {gap:.3f}", flush=True)
    print(f"h / e^2 = {C.h / C.e ** 2:.3f} ohm")


def condensation():
    """H86: being in step for particles with mass. N bosons that do not push on each other, in a bowl
    (levels n = 0, 1, 2, ... with (n + 1)(n + 2) / 2 states each, in units of the bowl's quantum), at
    the temperature T. Prediction: below T_c = (N / zeta(3))^(1/3) a share 1 - (T / T_c)^3 of all the
    particles sits in the one lowest state, although T_c is many quanta (the levels are far closer than
    T): they are there because they are alike, not because they are cold enough to fall there (the
    formula from memory). For a finite N the share is a little lower: the levels' count
    n^2 / 2 + 3 n / 2 + 1 has a second term, which holds (3/2) zeta(2) T^2 more particles above the
    lowest state, that is 3 zeta(2) / (2 zeta(3)^(2/3)) (T / T_c)^2 N^(-1/3) = 2.18 (T / T_c)^2 N^(-1/3).
    (A first version used 0.73 here from memory; that number is the shift of T_c, not this.)"""
    from scipy.special import zeta
    from scipy.optimize import brentq
    n = np.arange(0, 6000)
    deg = (n + 1) * (n + 2) / 2
    print("particles N   T_c (quanta)   T / T_c:    0.2      0.5      0.8      0.95     1.0      1.2")
    for N in (1e3, 1e5, 1e7):
        Tc = (N / zeta(3)) ** (1 / 3)
        row, row2 = [], []
        for tt in (0.2, 0.5, 0.8, 0.95, 1.0, 1.2):
            T = tt * Tc
            lvl = n[n < 60 * T + 50]; dg = deg[: len(lvl)]
            total = lambda mu: np.sum(dg / np.expm1((lvl - mu) / T)) - N
            mu = brentq(total, -50 * T, -1e-13)
            row.append(1 / np.expm1(-mu / T) / N)
            row2.append(max(1 - tt ** 3 - 3 * zeta(2) / (2 * zeta(3) ** (2 / 3)) * tt ** 2 * N ** (-1 / 3), 0))
        print(f"{N:8.0e}      {Tc:7.2f}        share in the lowest state:  " + "   ".join(f"{v:.4f}" for v in row))
        print(f"                             with the correction for finite N: " + "   ".join(f"{v:.4f}" for v in row2))
    print("                             1 - (T / T_c)^3:                   " + "   ".join(f"{max(1 - tt ** 3, 0):.4f}" for tt in (0.2, 0.5, 0.8, 0.95, 1.0, 1.2)))
    N, Tc = 1e5, (1e5 / zeta(3)) ** (1 / 3)
    T = 0.5 * Tc
    print(f"if the particles could be told apart (N = 1e5, T = T_c / 2 = {T:.1f} quanta): share in the lowest state {(1 - np.exp(-1 / T)) ** 3:.2e}")


def delay_line_memory():
    """H87: a memory made of a signal on its way. Bits are sent as pulses of a wave into a line (a plate,
    a fibre), read at the far end before they are lost, and written in again at the near end: what is
    stored is whatever is in transit. The line here has a mass term and a loss
    (u_tt = u_xx - m^2 u - g u_t), so pulses spread and weaken as in glass, and the reading adds noise.
    Predictions: (a) one pass over the line does what the line's k(w) = sqrt(w^2 - m^2 + i g w) says
    (the grid against that formula); (b) the line holds (transit time) / (time per bit) bits; fed back
    as it is, only amplified, the pattern is lost within a few passes (spreading and noise add up pass
    after pass); decided bit by bit against a threshold and written afresh, it is kept for as long as
    one cares to run; (c) with more noise the freshly written pattern is still lost in the end, at
    the rate (1/2) erfc(d / (2 sqrt 2 s)) per bit and pass, d the distance between a one and a zero at
    the detector and s the noise there. (d) What that gives for real lines, from transit time times
    bit rate."""
    from scipy.special import erfc
    from scipy.signal import hilbert
    from scipy import constants as C
    m, gam, Lline, wc = 0.3, 0.004, 200.0, 2.0
    kof = lambda w_: np.sqrt(w_ * w_ - m * m + 1j * gam * w_ + 0j)
    vg = np.real(kof(wc)) / wc                                      # group speed k / w
    sig, slot, bits = 1.2, 6.0, 64
    # (a) one pulse on the grid
    dx = 0.05
    dt = 0.5 * dx
    x = np.arange(0, Lline + 60, dx)
    iL = int(round(Lline / dx))
    u, uo = np.zeros(len(x)), np.zeros(len(x))
    t0, rec, ts = 8.0, [], []
    for step in range(int(275 / dt)):
        t = step * dt
        un = np.zeros(len(x))
        un[1:-1] = (2 * u[1:-1] - uo[1:-1] * (1 - gam * dt / 2) + dt * dt * ((u[2:] - 2 * u[1:-1] + u[:-2]) / dx ** 2 - m * m * u[1:-1])) / (1 + gam * dt / 2)
        un[0] = np.exp(-(t + dt - t0) ** 2 / (2 * sig ** 2)) * np.cos(wc * (t + dt - t0))
        uo, u = u, un
        if step % 4 == 0:
            ts.append(t + dt); rec.append(u[iL])
    ts, rec = np.array(ts), np.array(rec)
    env = np.abs(hilbert(rec))
    # the same pulse through the formula
    tt = ts
    a_in = np.exp(-(tt - t0) ** 2 / (2 * sig ** 2))
    W = -2 * np.pi * np.fft.fftfreq(len(tt), tt[1] - tt[0])        # envelope frequency (field ~ exp(-i w t))
    carried = lambda W_: wc + W_ > 1.2 * m                          # frequencies the line carries (the pulse has nothing outside them)
    a_out = np.fft.ifft(np.fft.fft(a_in) * np.where(carried(W), np.exp(1j * kof(np.where(carried(W), wc + W, wc)) * Lline), 0))
    def stats(e):
        near = np.abs(tt - tt[np.argmax(e)]) < 15
        e2, t2 = e[near] ** 2, tt[near]
        return tt[np.argmax(e)], e.max(), np.sqrt(np.sum(e2 * (t2 - np.sum(e2 * t2) / np.sum(e2)) ** 2) / np.sum(e2))
    sg, sf = stats(env), stats(np.abs(a_out))
    print(f"(a) one pulse over the line (length {Lline:.0f}, group speed {vg:.4f}):   arrival   height   width")
    print(f"    grid                                                  {sg[0]:7.2f}   {sg[1]:.4f}   {sg[2]:.3f}")
    print(f"    from k(w)                                             {sf[0]:7.2f}   {sf[1]:.4f}   {sf[2]:.3f}     (sent: height 1, width {sig / np.sqrt(2):.3f})")
    # (b), (c): many passes with the line's response
    dts = 0.25
    n = int(bits * slot / dts)
    tg = np.arange(n) * dts
    W = -2 * np.pi * np.fft.fftfreq(n, dts)
    Hline = np.where(carried(W), np.exp(1j * (kof(np.where(carried(W), wc + W, wc)) - np.real(kof(wc))) * Lline - 1j * W * Lline / vg), 0)   # one pass, the common delay and the carrier's phase taken out
    gain = np.exp(np.imag(kof(wc)) * Lline)
    centres = (np.arange(bits) + 0.5) * slot
    pulse = lambda c: np.exp(-((tg - c + n * dts / 2) % (n * dts) - n * dts / 2) ** 2 / (2 * sig ** 2))
    P = np.array([pulse(c) for c in centres])                       # the clean pulse of each slot
    Q = np.fft.ifft(np.fft.fft(P, axis=1) * Hline, axis=1)          # what each arrives as after one pass
    norm = np.real(np.sum(Q[0] * np.conj(Q[0])))
    rng = np.random.default_rng(71)
    pattern = rng.integers(0, 2, bits)
    write = lambda b: b @ P + 0j
    def read(a):
        return np.real(a @ np.conj(Q).T) / norm
    print(f"(b) the line holds {bits} bits (transit {Lline / vg:.0f}, {slot:.0f} per bit); loss per pass: amplitude x {1 / gain:.3f}")
    print("    pass:                                  1    2    3    5   10   20   50  200")
    for label, s_n, regen in (("fed back as it is, amplified: wrong bits", 0.01, False), ("decided and written afresh: wrong bits  ", 0.01, True)):
        a, out = write(pattern), {}
        for k in range(1, 201):
            a = np.fft.ifft(np.fft.fft(a) * Hline) + s_n * (rng.normal(size=n) + 1j * rng.normal(size=n))
            got = (read(a) > 0.5).astype(int)
            if k in (1, 2, 3, 5, 10, 20, 50, 200):
                out[k] = int(np.sum(got != pattern))
            a = write(got) if regen else a * gain
        print(f"    {label} " + " ".join(f"{out[k]:4d}" for k in (1, 2, 3, 5, 10, 20, 50, 200)), flush=True)
    print("(c) decided and written afresh, with more noise:  noise   wrong decisions per bit and pass   (1/2) erfc(d / (2 sqrt 2 s))   passes the pattern lasts by the formula (1 / (64 x rate))")
    one = read(np.fft.ifft(np.fft.fft(write(np.ones(bits))) * Hline))
    zero_next_to_ones = read(np.fft.ifft(np.fft.fft(write(np.array([1, 0] * (bits // 2)))) * Hline))[1::2]
    d = one.min() - zero_next_to_ones.max()
    for s_n in (0.15, 0.2, 0.3):
        s_det = s_n / np.sqrt(norm)                                 # noise of the detector's sum, real part
        passes, wrong = 3000, 0
        for k in range(passes):
            cur = rng.integers(0, 2, bits)
            a = np.fft.ifft(np.fft.fft(write(cur)) * Hline) + s_n * (rng.normal(size=n) + 1j * rng.normal(size=n))
            wrong += np.sum((read(a) > 0.5).astype(int) != cur)
        rate = wrong / (passes * bits)
        pred = 0.5 * erfc(d / (2 * np.sqrt(2) * s_det))
        seen = f"{rate:.3e}" if wrong else f"none in {passes * bits}"
        print(f"                                                   {s_n:.2f}    {seen:16s}                    {pred:.3e}                    {1 / (bits * pred):.3g}", flush=True)
    print(f"    (a one reads {one.min():.3f} to {one.max():.3f}, a zero between ones up to {zero_next_to_ones.max():.3f}: d = {d:.3f})")
    print("(d) bits in transit = length x index / c x bit rate (index of glass 1.5 and speed of sound in glass 5.5 km/s from memory):")
    for label, length, speed, rate in (("light through a glass plate, 10 cm, 10 Gbit/s", 0.1, C.c / 1.5, 1e10), ("the same at 100 Gbit/s", 0.1, C.c / 1.5, 1e11),
                                       ("the same folded by mirrors, 1000 passes, 100 Gbit/s", 100.0, C.c / 1.5, 1e11), ("1 km of fibre, 10 Gbit/s", 1e3, C.c / 1.5, 1e10),
                                       ("sound through the 10 cm plate, 10 Mbit/s", 0.1, 5.5e3, 1e7), ("fibre needed for 1 Gbit at 100 Gbit/s", C.c / 1.5 * 1e9 / 1e11, C.c / 1.5, 1e11)):
        print(f"    {label:52s} length {length:10.4g} m   transit {length / speed:.3g} s   bits {length / speed * rate:.3g}")


def plate_channels():
    """H88: how many independent signals cross a plate. Asked after H87: with N cables round a plate,
    sending from different angles, are there N x N places for data? In a medium where waves add (glass,
    a metal plate for radio), beams that cross pass through each other and nothing is kept where they
    cross. What N senders and N receivers have between them is a table of N x N paths, but the number
    of signals that can be told apart is the number of that table's singular values that are not
    negligible. Predictions (formulas from memory): (a) two facing edges of width W a distance D apart
    carry about 2 (sqrt(D^2 + W^2) - D) / lambda independent signals; (b) a round plate of radius R
    takes 2 k R + 1 from outside (k = 2 pi / lambda), that is two per wavelength of its rim; (c) so with
    N cables on one half of the rim sending to N on the other half the count is N while N is small and
    stops near two per wavelength of the plate's width: never N^2.
    The field of a point source in a plate is the Hankel function H_0(k r) (from memory)."""
    from scipy.special import hankel1
    from scipy import constants as C
    lam = 1.0
    k = 2 * np.pi / lam
    G = lambda a, b: hankel1(0, k * np.linalg.norm(a[:, None, :] - b[None, :, :], axis=2))
    count = lambda sv, f: int(np.sum(sv > f * sv[0]))
    print("(a) two facing edges:  W / lambda   D / W   singular values above 1/2, 1/10, 1/1000 of the largest   2 (sqrt(D^2 + W^2) - D) / lambda")
    for W, ratio in ((20.0, 0.5), (20.0, 1.0), (20.0, 3.0), (40.0, 1.0), (40.0, 3.0)):
        D = ratio * W
        y = np.linspace(-W / 2, W / 2, int(8 * W) + 1)
        src = np.stack([np.zeros_like(y), y], 1); rcv = np.stack([np.full_like(y, D), y], 1)
        sv = np.linalg.svd(G(rcv, src), compute_uv=False)
        print(f"                        {W:4.0f}         {ratio:3.1f}     {count(sv, 0.5):3d}, {count(sv, 0.1):3d}, {count(sv, 1e-3):3d}                                        {2 * (np.sqrt(D * D + W * W) - D) / lam:.1f}", flush=True)
    rng = np.random.default_rng(73)
    print("(b) a round plate, senders on a ring outside it, the field read at 3000 points inside:")
    print("    k R     singular values above 1/2, 1/10, 1/1000 of the largest   2 k R + 1")
    for kR in (10.0, 20.0, 40.0):
        R = kR / k
        ang = np.linspace(0, 2 * np.pi, 400, endpoint=False)
        src = 1.5 * R * np.stack([np.cos(ang), np.sin(ang)], 1)
        rr, aa = R * np.sqrt(rng.random(3000)), rng.uniform(0, 2 * np.pi, 3000)
        rcv = np.stack([rr * np.cos(aa), rr * np.sin(aa)], 1)
        sv = np.linalg.svd(G(rcv, src), compute_uv=False)
        print(f"    {kR:4.0f}    {count(sv, 0.5):3d}, {count(sv, 0.1):3d}, {count(sv, 1e-3):3d}                                           {2 * kR + 1:.0f}", flush=True)
    kR = 60.0
    R = kR / k
    print(f"(c) N cables on the left half of the rim sending to N on the right half (k R = {kR:.0f}; across the plate's width 2 x width / lambda = {4 * R / lam:.0f}):")
    print("    N senders   paths in the table N^2   signals that can be told apart (above 1/10, 1/1000 of the largest)")
    for N in (5, 10, 20, 40, 80, 160, 320):
        ang = (np.arange(N) + 0.5) * np.pi / N
        left = R * np.stack([-np.sin(ang), np.cos(ang)], 1)
        right = R * np.stack([np.sin(ang), np.cos(ang)], 1)
        sv = np.linalg.svd(G(right, left), compute_uv=False)
        print(f"    {N:4d}        {N * N:6d}                   {count(sv, 0.1):3d}, {count(sv, 1e-3):3d}", flush=True)
    lam_g, Rm = 1e-6 / 1.5, 0.05
    ports = 2 * 2 * np.pi * Rm / lam_g
    print(f"(d) a glass plate 10 cm across, light of 1 micrometre (0.67 in the glass): ceiling {ports:.2e} signals at once;")
    for rate in (1e10, 1e11):
        print(f"    each holding {2 * Rm * 1.5 / C.c * rate:.0f} bits in transit at {rate / 1e9:.0f} Gbit/s: {ports * 2 * Rm * 1.5 / C.c * rate:.2e} bits in all")


def pass_through():
    """H89: pulses that pass through each other and remember it. In H88 crossing waves merely add. In
    the pendulum chain (phi_tt = phi_xx - sin phi) the twists of H50 are far from adding (each is a
    whole turn), yet a twist and a counter-twist sent at each other should come out with their shapes
    and speeds unchanged, each only moved ahead by 2 sqrt(1 - v^2) ln(1 / v) compared with where it
    would have been (from the solution 4 arctan(sinh(g v t) / (v cosh(g x))), which we had from memory;
    the shift is derived from it here). Nothing should be left behind as ripples. The start is two
    single twists far apart, not that solution."""
    dx = 0.04
    dt = 0.5 * dx
    x = np.arange(-90, 90 + dx / 2, dx)
    x0 = 25.0
    print("speed   place of the right-going twist at the end   where it would have been   moved ahead   2 sqrt(1 - v^2) ln(1 / v)   speed after   energy in ripples / total")
    for v in (0.2, 0.4, 0.6, 0.8):
        g = 1 / np.sqrt(1 - v * v)
        kink = lambda t: 4 * np.arctan(np.exp(g * (x + x0 - v * t)))
        anti = lambda t: 4 * np.arctan(np.exp(-g * (x - x0 + v * t)))
        phi = kink(0) + anti(0) - 2 * np.pi
        e = 1e-5
        vel = (kink(e) + anti(e) - kink(-e) - anti(-e)) / (2 * e)
        def acc(p):
            a = np.zeros_like(p)
            a[1:-1] = (p[2:] - 2 * p[1:-1] + p[:-2]) / dx ** 2 - np.sin(p[1:-1])
            return a
        def energy_density(p, w):
            d = np.zeros_like(p); d[1:-1] = (p[2:] - p[:-2]) / (2 * dx)
            return 0.5 * w * w + 0.5 * d * d + 1 - np.cos(p)
        def place(p):                                               # the right-going twist after the meeting: where phi crosses -pi on the right
            i = np.where((x[:-1] > 0) & (p[:-1] < -np.pi) & (p[1:] >= -np.pi))[0]
            return x[i[0]] + dx * (-np.pi - p[i[0]]) / (p[i[0] + 1] - p[i[0]]) if len(i) else np.nan
        T = (x0 + 30) / v
        a = acc(phi)
        marks = {}
        nsteps = int(T / dt)
        for step in range(nsteps + 1):
            if step in (nsteps - int(10 / dt), nsteps):
                marks[step] = place(phi)
            vel += 0.5 * dt * a
            phi += dt * vel
            phi[0] = phi[-1] = 0.0
            a = acc(phi)
            vel += 0.5 * dt * a
        t_end = nsteps * dt
        xe = marks[nsteps]
        speed = (marks[nsteps] - marks[nsteps - int(10 / dt)]) / (int(10 / dt) * dt)
        ed = energy_density(phi, vel)
        near = (np.abs(x - xe) < 8 * np.sqrt(1 - v * v) + 2) | (np.abs(x + xe) < 8 * np.sqrt(1 - v * v) + 2)
        print(f"{v:.1f}     {xe:8.3f}                                      {-x0 + v * t_end:8.3f}                   {xe - (-x0 + v * t_end):+.3f}        {2 * np.sqrt(1 - v * v) * np.log(1 / v):.3f}                       {speed:.4f}        {np.sum(ed[~near]) / np.sum(ed):.1e}", flush=True)


def two_junctions():
    """H90: two junctions in a ring measure flux in units of h / 2e. Two junctions of H68 side by side
    in a superconducting ring threaded by the flux F (in units of h / 2e); the phase must close round
    the ring, so the two phases differ by 2 pi F (plus pi b j for a ring with self-induction b carrying
    the circulating current j). Predictions for a ring of small self-induction: the largest current
    the pair carries without a voltage is 2 |cos(pi F)|, repeating with each flux quantum and vanishing
    at half a quantum; above it the mean voltage is (1/2) sqrt(I^2 - 4 cos^2(pi F)) (the two junctions'
    resistances side by side make one half; a first version left out that half); a ring with more
    self-induction is modulated less."""
    from scipy import constants as C
    def voltage(I, F, b, T=300.0, dt=0.01):
        p = np.array([0.1, 0.1 - 2 * np.pi * F])
        def f(p_):
            j = (p_[0] - p_[1] - 2 * np.pi * F) / (np.pi * b)
            return np.array([I / 2 - j - np.sin(p_[0]), I / 2 + j - np.sin(p_[1])])
        n = int(T / dt)
        start = None
        for step in range(n):
            if step == n // 3:
                start = p.copy()
            k1 = f(p); k2 = f(p + dt / 2 * k1); k3 = f(p + dt / 2 * k2); k4 = f(p + dt * k3)
            p = p + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        return np.mean(p - start) / ((n - n // 3) * dt)
    def largest(F, b):
        lo, hi = 0.0, 2.2
        for _ in range(12):
            mid = 0.5 * (lo + hi)
            lo, hi = (mid, hi) if voltage(mid, F, b, T=200.0) < 2e-3 else (lo, mid)
        return 0.5 * (lo + hi)
    print("flux F   largest current without voltage (b = 0.05)   2 |cos(pi F)|   the same for b = 1   voltage at I = 2.5 (b = 0.05)   (1/2) sqrt(I^2 - 4 cos^2(pi F))")
    for F in (0.0, 0.125, 0.25, 0.375, 0.5, 0.75, 1.0):
        print(f"{F:5.3f}    {largest(F, 0.05):.4f}                                        {2 * abs(np.cos(np.pi * F)):.4f}          {largest(F, 1.0):.4f}               "
              f"{voltage(2.5, F, 0.05):.4f}                         {0.5 * np.sqrt(2.5 ** 2 - 4 * np.cos(np.pi * F) ** 2):.4f}", flush=True)
    q = C.h / (2 * C.e)
    print(f"h / 2e = {q:.4e} weber: one quantum through a ring of 1 mm^2 is a field of {q / 1e-6 * 1e9:.2f} nanotesla")


def coincidence_memory():
    """H91: charging where two pulses meet. Asked after H88: pulses do pass through each other, but can
    the place where they cross not be charged, as in the old memory chips? Where two equal pulses
    overlap the field is doubled and its square is four times one pulse's. Give the medium something
    that responds only above a threshold set between the two (it stores charge at the rate
    max(0, u^2 - threshold)) and keeps what it stored. Predictions: (a) on one line, a train of pulses
    from the left and a single pulse from the right leave charge exactly where each pair met,
    x = (L + t_right - t_left) / 2, and nowhere else: the pattern in time is written out in space, by
    timing alone; (b) the stored charge makes the line a little stiffer there, and a weak pulse sent in
    later (below the threshold, so it writes nothing) is echoed back from each charged spot at the time
    2 x: the pattern is read by timing; (c) on 4 + 4 crossing lines, a pulse on line i and a pulse on
    line j timed to meet at their crossing charge that one crossing among 16; mistimed by a few pulse
    widths they charge nothing: N + N lines, N x N cells."""
    L, dx = 100.0, 0.05
    dt = 0.5 * dx
    x = np.arange(-10.0, L + 10.0 + dx / 2, dx)                    # the line is 0 .. L; beyond its ends the waves run off and are swallowed
    i0, iL = int(round(10.0 / dx)), int(round((L + 10.0) / dx))
    w, A = 0.5, 1.0
    thr = (1.5 * A) ** 2
    pattern = [1, 0, 1, 1, 0, 0, 1, 0]
    slot = 10.0
    t_left = [10.0 + slot * i for i, b in enumerate(pattern) if b]
    t_right = 10.0 + slot * (len(pattern) - 1) + 20.0 - L + 60.0   # chosen so the meetings fall inside the line
    pulse = lambda t, t0: A * np.exp(-(t - t0) ** 2 / (2 * w * w))
    dpulse = lambda t, t0: -A * (t - t0) / (w * w) * np.exp(-(t - t0) ** 2 / (2 * w * w))
    mur = (dt - dx) / (dt + dx)
    def run(T, left, right, stiff=None, record=False):
        c2 = np.ones(len(x) - 1) if stiff is None else 1 + 0.5 * (stiff[1:] + stiff[:-1])
        u, uo = np.zeros(len(x)), np.zeros(len(x))
        q = np.zeros(len(x)); rec = []
        for step in range(int(T / dt)):
            t = step * dt
            un = np.zeros(len(x))
            un[1:-1] = 2 * u[1:-1] - uo[1:-1] + dt * dt * (c2[1:] * (u[2:] - u[1:-1]) - c2[:-1] * (u[1:-1] - u[:-2])) / dx ** 2
            un[i0] += dt * dt / dx * 2 * sum(dpulse(t, t0) for t0 in left)      # a source 2 g'(t) at a point sends the pulse g both ways
            un[iL] += dt * dt / dx * 2 * sum(dpulse(t, t0) for t0 in right)
            un[0] = u[1] + mur * (un[1] - u[0])
            un[-1] = u[-2] + mur * (un[-2] - u[-1])
            uo, u = u, un
            q[i0 + 20:iL - 20] += dt * np.maximum(u[i0 + 20:iL - 20] ** 2 - thr, 0.0)
            if record:
                rec.append((t + dt, u[i0 + int(2.0 / dx)]))
        return q, np.array(rec)
    q, _ = run(t_right + L + 20, t_left, [t_right])
    print("(a) a train from the left and one pulse from the right:")
    print("    slot   bit sent   meeting place predicted   charge stored there   charge half-way to the next place")
    meets = [(L + t_right - (10.0 + slot * i)) / 2 for i in range(len(pattern))]
    for i, b in enumerate(pattern):
        xm = meets[i]
        print(f"    {i}      {b}          {xm:6.2f}                    {q[np.abs(x - xm) < 1.0].sum() * dx:.4f}                {q[np.abs(x - xm - slot / 4) < 1.0].sum() * dx:.4f}")
    qa, _ = run(t_right + L + 20, t_left, [])
    print(f"    charge stored in all: {q.sum() * dx:.4f}; with the train alone (no pulse from the right): {qa.sum() * dx:.4f}")
    kappa = 0.2 / q.max()                                          # the fullest spot is a fifth stiffer
    probe_t = 5.0
    _, rec = run(2 * L + 30, [probe_t], [], stiff=kappa * q, record=True)
    _, rec0 = run(2 * L + 30, [probe_t], [], record=True)
    echo = rec[:, 1] - rec0[:, 1]
    print("(b) a weak pulse sent in from the left afterwards; echoes at the left end:")
    print("    slot   echo expected at t   largest echo within 1.5 of that time   bit read   bit sent")
    level = max(np.max(np.abs(echo[np.abs(rec[:, 0] - (probe_t + 2 * (xm - 2.0) + 2.0)) < 1.5])) for xm, b in zip(meets, pattern) if b)
    good = 0
    for i, b in enumerate(pattern):
        te = probe_t + 2 * meets[i] - 2.0                           # out to the spot and back to the listening point at x = 2
        e = np.max(np.abs(echo[np.abs(rec[:, 0] - te) < 1.5]))
        got = int(e > 0.3 * level)
        good += got == b
        print(f"    {i}      {te:6.1f}               {e:.5f}                               {got}          {b}")
    qr, _ = run(2 * L + 30, [probe_t], [], stiff=kappa * q)
    print(f"    bits read right: {good} of {len(pattern)}; charge written by the reading pulse: {qr.sum() * dx:.4f}")
    # (c) crossing lines: the cell (i, j) sits at the distance xs[j] along row i and ys[i] along column j
    N = 4
    xs = ys = 10.0 + 8.0 * np.arange(N)
    tgrid = np.arange(0, 600, 0.01)
    def write(pairs, mistime=0.0):
        stored = np.zeros((N, N))
        t0 = 20.0
        for (a, b) in pairs:
            row_t, col_t = t0, t0 + xs[b] - ys[a] + mistime       # so that both reach the crossing (a, b) at once
            for i in range(N):
                for j in range(N):
                    f = (pulse(tgrid, row_t + xs[j]) if i == a else 0.0) + (pulse(tgrid, col_t + ys[i]) if j == b else 0.0)
                    stored[i, j] += np.sum(np.maximum(f * f - thr, 0.0)) * 0.01
            t0 += 80.0
        return stored
    pairs = [(0, 0), (0, 3), (1, 2), (2, 1), (3, 0), (3, 3)]
    st = write(pairs)
    print(f"(c) {N} + {N} lines, {N * N} crossings; pulse pairs timed to meet at {pairs}:")
    for i in range(N):
        print("    " + "  ".join(f"{st[i, j]:.3f}" for j in range(N)))
    for mis in (0.5, 1.0, 2.0, 4.0):
        print(f"    the same pairs mistimed by {mis} (pulse width {w}): charge in all {write(pairs, mis).sum():.4f} (well timed: {st.sum():.4f})")


def focus_by_timing():
    """H92: cables round a plate, timed to meet at a point. H88 counted the signals N cables can carry
    at once: N. H91 showed that a threshold stores charge where pulses meet. Put the two together in a
    round plate whose material has such a threshold everywhere: N senders on the rim, each timed (here:
    given the phase) so that all their waves arrive in step at one chosen point. Predictions: the waves
    add up there to a spot about 0.36 wavelengths across (the square of the Bessel function J_0), with
    the strongest rings round it at 0.16 of its height, so a threshold at half the height charges that
    spot and nothing else; the spot can be put anywhere, so the number of cells that can be written
    one at a time is about the plate's area over (lambda / 2)^2, which for N = 2 k R cables is
    N^2 / (4 pi): of the order N x N after all, though only N at once (H88); with fewer cables than
    two per wavelength of rim, false spots appear and cells are lost. (That last part turned out
    wrong: the false spots stay below half the height down to far fewer cables; the scan was then
    extended downwards to find where it does fail.)"""
    from scipy.special import hankel1
    lam = 1.0
    k = 2 * np.pi / lam
    kR = 60.0
    R = kR / k
    gx = np.arange(-R, R + 1e-9, lam / 10)
    X, Y = np.meshgrid(gx, gx, indexing="ij")
    inside = X ** 2 + Y ** 2 < (0.97 * R) ** 2
    pts = np.stack([X[inside], Y[inside]], 1)
    cell = lam / 2
    cx = np.arange(-R, R, cell)
    CX, CY = np.meshgrid(cx, cx, indexing="ij")
    cm = CX ** 2 + CY ** 2 < (0.8 * R) ** 2
    cells = np.stack([CX[cm], CY[cm]], 1)
    print(f"plate of radius {R:.2f} wavelengths (k R = {kR:.0f}); area / (lambda / 2)^2 = {np.pi * R * R / cell ** 2:.0f}; cells tried (within 0.8 R, half a wavelength apart): {len(cells)}")
    print("cables N   spot width at half height (wavelengths)   strongest elsewhere / spot (focus at the centre)   cells written alone, of those tried   N^2 / (4 pi)   ln(points) / N")
    line = np.stack([np.arange(0, 1.2, 0.002), np.zeros(600)], 1)   # a fine line out from the centre, for the spot's width
    for N in (6, 8, 12, 16, 20, 30, 60, 120, 240):
        ang = np.linspace(0, 2 * np.pi, N, endpoint=False)
        src = R * np.stack([np.cos(ang), np.sin(ang)], 1)
        G = hankel1(0, k * np.linalg.norm(pts[:, None, :] - src[None, :, :], axis=2))
        Gc = hankel1(0, k * np.linalg.norm(cells[:, None, :] - src[None, :, :], axis=2))
        # focus at the centre
        g0 = hankel1(0, k * np.linalg.norm(src, axis=1))
        I0 = np.abs(G @ np.conj(g0) / np.sum(np.abs(g0) ** 2)) ** 2
        rad = np.linalg.norm(pts, axis=1)
        Il = np.abs(hankel1(0, k * np.linalg.norm(line[:, None, :] - src[None, :, :], axis=2)) @ np.conj(g0) / np.sum(np.abs(g0) ** 2)) ** 2
        half = line[np.argmax(Il < 0.5 * Il[0]), 0]
        side = I0[rad > 0.45].max()
        ok = 0
        for c in range(len(cells)):
            wgt = np.conj(Gc[c]) / np.sum(np.abs(Gc[c]) ** 2)       # each cable's size and timing so that all arrive in step at this cell, total 1 there
            I = np.abs(G @ wgt) ** 2
            written = pts[I > 0.5]
            ok += len(written) > 0 and np.all(np.linalg.norm(written - cells[c], axis=1) < 0.45 * lam)
        print(f"{N:4d}       {2 * half:.2f}                                        {side:.3f}                                              {ok:5d} of {len(cells)}                     {N * N / (4 * np.pi):6.0f}         {np.log(len(pts)) / N:.2f}", flush=True)
    print(f"J_0^2 falls to half at the width {2 * 1.1263 / k:.3f} wavelengths; its strongest ring is 0.162 of the centre")


def read_by_focus():
    """H93: reading the plate of H92. Some of the 737 cells have been written (each written cell
    scatters a little of what reaches it). To read one cell, the cables send so that their waves meet
    in step at it, and what comes back is collected with the same timing; the answer is 1 from a
    written cell. Every other written cell adds a little, by the size of the rings of H92 squared and
    with a phase of its own. Predictions: with few cells written, every cell is read right; as more
    are written the stray contributions add up as the square root of their number and readings start
    to fail; more cables do not cure that once the rings are those of J_0 (from 60 cables on).
    Each wave is scattered once only (weak scatterers), and one frequency is used.
    (b) Written after (a) had failed: read all cells at once instead. Send from each cable in turn and
    listen on all: the table of N x N paths of H88, of which N (N + 1) / 2 are different numbers, each
    the sum over the written cells of (path from cable j to the cell) x (path from the cell to cable
    l). Solve those equations for the cells. Prediction: this works when N (N + 1) / 2 is at least the
    number of cells (N >= 38 for 737) and fails below, with 1 % noise on the table. (The count was
    wrong by a factor 2: each number in the table has a size and a phase, so there are N (N + 1) real
    equations, and N >= 27 should do.)"""
    from scipy.special import hankel1
    lam = 1.0
    k = 2 * np.pi / lam
    R = 60.0 / k
    cx = np.arange(-R, R, lam / 2)
    CX, CY = np.meshgrid(cx, cx, indexing="ij")
    cm = CX ** 2 + CY ** 2 < (0.8 * R) ** 2
    cells = np.stack([CX[cm], CY[cm]], 1)
    M = len(cells)
    rng = np.random.default_rng(79)
    print(f"{M} cells half a wavelength apart; a cell is read as written when the collected signal exceeds one half")
    print("cables N   share written:  1 %          5 %          20 %         50 %         (wrong readings of 737; largest stray signal at an empty cell)")
    for N in (20, 30, 60, 120, 240):
        ang = np.linspace(0, 2 * np.pi, N, endpoint=False)
        src = R * np.stack([np.cos(ang), np.sin(ang)], 1)
        Gc = hankel1(0, k * np.linalg.norm(cells[:, None, :] - src[None, :, :], axis=2))
        Wt = np.conj(Gc) / np.sum(np.abs(Gc) ** 2, axis=1, keepdims=True)
        F = Gc @ Wt.T                                               # F[c', c]: the field at cell c' when the cables aim at cell c (1 at c' = c)
        row = []
        for share in (0.01, 0.05, 0.2, 0.5):
            wrong, stray = 0, 0.0
            for trial in range(5):
                written = rng.random(M) < share
                sig = np.abs((F[written, :] ** 2).sum(0))           # out to the written cells and back by the same way
                wrong += np.sum((sig > 0.5) != written)
                stray = max(stray, sig[~written].max())
            row.append(f"{wrong / 5:6.1f} ({stray:.2f})")
        print(f"{N:4d}                       " + "  ".join(row), flush=True)
    print("(b) the whole table at once (half the cells written, 1 % noise):")
    print("    cables N   real equations N (N + 1)   wrong readings of 737   largest error in a cell's value")
    for N in (20, 24, 26, 27, 28, 30, 40, 60, 120):
        ang = np.linspace(0, 2 * np.pi, N, endpoint=False)
        src = R * np.stack([np.cos(ang), np.sin(ang)], 1)
        Gc = hankel1(0, k * np.linalg.norm(cells[:, None, :] - src[None, :, :], axis=2))
        ju, lu = np.triu_indices(N)
        A = (Gc[:, ju] * Gc[:, lu]).T                               # one row for each pair of cables, one column for each cell
        written = (rng.random(M) < 0.5).astype(float)
        S = A @ written
        S = S + 0.01 * np.sqrt(np.mean(np.abs(S) ** 2) / 2) * (rng.normal(size=len(S)) + 1j * rng.normal(size=len(S)))
        est = np.linalg.lstsq(np.vstack([A.real, A.imag]), np.concatenate([S.real, S.imag]), rcond=None)[0]
        print(f"    {N:4d}       {N * (N + 1):6d}                     {int(np.sum((est > 0.5) != (written > 0.5))):4d}                    {np.max(np.abs(est - written)):.3f}", flush=True)


def read_by_peak():
    """H94: reading by the peak itself. Asked after H93: the waves meet and pile up at one point, like
    rings in water running together; can the reading check for that property? In H93 (a) a written
    cell answered in proportion to the field reaching it, and the answers of all the other written
    cells, each small, added up with one sign and drowned the reading. Let the written cells answer
    to the peak instead. Three kinds of answer are compared, the cables aiming at one cell at a time:
    in proportion (H93 (a) again); as the square of the field, sent back at twice the frequency and
    collected with the timing for that frequency; and only where the field's square exceeds one half
    (a threshold, as in the writing of H92). Predictions, written before the run: in proportion fails
    beyond 1 % written (known); the square works with half the cells written, the strays now having
    both signs and falling faster with distance, about 0.06 of the signal in the root mean square (our
    estimate: the sum of 1 / (pi k d)^3 over the written cells); the threshold reads every cell right
    at any share written from 60 cables on, and fails where the writing failed (20 cables)."""
    from scipy.special import hankel1
    lam = 1.0
    k = 2 * np.pi / lam
    R = 60.0 / k
    cx = np.arange(-R, R, lam / 2)
    CX, CY = np.meshgrid(cx, cx, indexing="ij")
    cm = CX ** 2 + CY ** 2 < (0.8 * R) ** 2
    cells = np.stack([CX[cm], CY[cm]], 1)
    M = len(cells)
    rng = np.random.default_rng(83)
    def aim(N, kk):
        ang = np.linspace(0, 2 * np.pi, N, endpoint=False)
        src = R * np.stack([np.cos(ang), np.sin(ang)], 1)
        Gc = hankel1(0, kk * np.linalg.norm(cells[:, None, :] - src[None, :, :], axis=2))
        return Gc @ (np.conj(Gc) / np.sum(np.abs(Gc) ** 2, axis=1, keepdims=True)).T   # [c', c]: the field at c' when aiming at c
    print(f"{M} cells half a wavelength apart; wrong readings of {M} (mean of 5 patterns), and in brackets the largest stray signal at an empty cell and the smallest signal at a written one")
    print("cables N   answer              1 % written           5 %                   20 %                  50 %")
    for N in (20, 30, 60, 120):
        F1, F2 = aim(N, k), aim(N, 2 * k)
        kinds = (("in proportion      ", F1 * F1),
                 ("square, at twice f ", F1 * F1 * F2),
                 ("above a threshold  ", np.where(np.abs(F1) ** 2 > 0.5, F1 * F1, 0.0)))
        for name, K in kinds:
            row = []
            for share in (0.01, 0.05, 0.2, 0.5):
                wrong, stray, least = 0, 0.0, 9.0
                for trial in range(5):
                    written = rng.random(M) < share
                    sig = np.abs(K[written, :].sum(0))
                    wrong += np.sum((sig > 0.5) != written)
                    stray = max(stray, sig[~written].max())
                    least = min(least, sig[written].min())
                row.append(f"{wrong / 5:6.1f} ({stray:.2f}, {least:.2f})")
            print(f"{N:4d}       {name} " + "  ".join(row), flush=True)
        if N == 60:
            written = rng.random(M) < 0.5
            K = F1 * F1 * F2
            s = K[written, :].sum(0) - written
            print(f"           square, half written: strays' root mean square {np.sqrt(np.mean(np.abs(s) ** 2)):.3f}; mean of their real part {s.real.mean():+.3f}")


def few_cables():
    """H95: two or three cables. Asked after H92: with two or three cables and the right shift of phase,
    can the meeting place be timed to reach the whole plate? Predictions, written before the run:
    (a) with one frequency, two cables are in step along bands that cover half the plate, and three
    along a lattice of spots; shifting the phases moves the pattern over every point, but always many
    places at once: no cell is written alone; (b) with one short pulse from each cable instead (many
    frequencies), two pulses meet along a curve, but three meet in one point only (two differences of
    arrival time fix a point in a plane), so with a threshold between two pulses and three, three
    cables write most cells alone; the spot is as wide as the pulse; near a cable its own pulse alone
    is above the threshold, so a zone by the rim is lost.
    The pulse is taken to keep its shape and fall as 1 / sqrt(distance) (in a plane a pulse also
    leaves a wake behind it, left out here); each cable's size is set so that all arrive equal."""
    from scipy.special import hankel1
    lam = 1.0
    k = 2 * np.pi / lam
    R = 60.0 / k
    gx = np.arange(-R, R + 1e-9, 0.1)
    X, Y = np.meshgrid(gx, gx, indexing="ij")
    rr = np.sqrt(X ** 2 + Y ** 2)
    pin = np.stack([X[rr < 0.8 * R], Y[rr < 0.8 * R]], 1)
    prim = np.stack([X[(rr >= 0.8 * R) & (rr < 0.97 * R)], Y[(rr >= 0.8 * R) & (rr < 0.97 * R)]], 1)
    cx = np.arange(-R, R, 0.5)
    CX, CY = np.meshgrid(cx, cx, indexing="ij")
    cm = CX ** 2 + CY ** 2 < (0.8 * R) ** 2
    cells = np.stack([CX[cm], CY[cm]], 1)
    def cables(N):
        ang = np.pi / 2 + np.linspace(0, 2 * np.pi, N, endpoint=False)
        return R * np.stack([np.cos(ang), np.sin(ang)], 1)
    print(f"(a) one frequency, aimed at the centre (plate of radius {R:.2f} wavelengths):")
    print("    cables   share of the plate above half the peak   separate patches above half   cells written alone, of 737")
    from scipy.ndimage import label
    for N in (2, 3, 4, 6):
        src = cables(N)
        G = hankel1(0, k * np.sqrt((X[..., None] - src[:, 0]) ** 2 + (Y[..., None] - src[:, 1]) ** 2))
        g0 = hankel1(0, k * np.linalg.norm(src, axis=1))
        I = np.abs(G @ np.conj(g0) / np.sum(np.abs(g0) ** 2)) ** 2
        m = (I > 0.5) & (rr < 0.8 * R)
        Gp = hankel1(0, k * np.linalg.norm(pin[:, None, :] - src[None, :, :], axis=2))
        Gc = hankel1(0, k * np.linalg.norm(cells[:, None, :] - src[None, :, :], axis=2))
        ok = 0
        for c in range(0, len(cells), 7):
            Ic = np.abs(Gp @ (np.conj(Gc[c]) / np.sum(np.abs(Gc[c]) ** 2))) ** 2
            wr = pin[Ic > 0.5]
            ok += len(wr) > 0 and np.all(np.linalg.norm(wr - cells[c], axis=1) < 0.45)
        print(f"    {N}        {m.sum() / (rr < 0.8 * R).sum():.3f}                                    {label(m)[1]:5d}                         {ok} of {len(cells[::7])} tried")
    print("(b) one short pulse from each cable, timed to arrive together; threshold between N - 1 pulses and N:")
    print("    cables   pulse width   cells written alone (inner plate), of 737   mean width of the written spot   targets for which the rim zone is also written")
    def peak(P, src, tgt, w, fall=True):
        d = np.linalg.norm(P[:, None, :] - src[None, :, :], axis=2)            # distance from each cable
        dt_ = np.linalg.norm(tgt[None, :] - src, axis=1)
        a = np.sqrt(dt_[None, :] / np.maximum(d, 0.05)) if fall else np.ones_like(d)   # sizes on arrival (1 at the target)
        tau = d - dt_[None, :]                                                  # arrival times (0 at the target)
        N = src.shape[0]
        cand = [tau[:, j] for j in range(N)]
        for i in range(N):
            for j in range(i + 1, N):
                cand.append((tau[:, i] + tau[:, j]) / 2)
                cand.append((a[:, i] * tau[:, i] + a[:, j] * tau[:, j]) / (a[:, i] + a[:, j]))
        cand.append((a * tau).sum(1) / a.sum(1))
        cand.append(np.zeros(len(P)))
        best = np.zeros(len(P))
        for t in cand:
            best = np.maximum(best, (a * np.exp(-(t[:, None] - tau) ** 2 / (2 * w * w))).sum(1))
        return best
    for N in (2, 3, 4, 6):
        src = cables(N)
        for w in (0.1, 0.2, 0.4):
            thr = N - 0.5
            ok, size, rim = 0, [], 0
            for c in range(len(cells)):
                b = peak(pin, src, cells[c], w)
                wr = pin[b > thr]
                alone = len(wr) > 0 and np.all(np.linalg.norm(wr - cells[c], axis=1) < 0.45)
                ok += alone
                if alone:
                    size.append(2 * np.sqrt(len(wr) * 0.01 / np.pi))
                rim += np.any(peak(prim, src, cells[c], w) > thr)
            print(f"    {N}        {w:.1f}           {ok:4d}                                        {np.mean(size) if size else float('nan'):.2f}                             {rim} of {len(cells)}", flush=True)
    # check of the shortcut for the largest value in time, on a full grid of times
    src = cables(3); w = 0.2; worst = 0.0
    for c in (0, 200, 400, 700):
        d = np.linalg.norm(pin[::9, None, :] - src[None, :, :], axis=2)
        dt_ = np.linalg.norm(cells[c][None, :] - src, axis=1)
        a = np.sqrt(dt_[None, :] / np.maximum(d, 0.05)); tau = d - dt_[None, :]
        full = np.zeros(len(d))
        for t in np.arange(tau.min() - 1, tau.max() + 1, 0.02):
            full = np.maximum(full, (a * np.exp(-(t - tau) ** 2 / (2 * w * w))).sum(1))
        worst = max(worst, np.max(np.abs(full - peak(pin[::9], src, cells[c], w))))
    print(f"    the shortcut for the largest value in time against a full scan of times (4 targets, 3 cables): largest difference {worst:.3f}")
    # added after the run: why three cables reach only the cells near the middle
    src = cables(3); w = 0.2
    ok_flat, two, lone = 0, 0, 0
    for c in range(len(cells)):
        wr = pin[peak(pin, src, cells[c], w, fall=False) > 2.5]
        ok_flat += len(wr) > 0 and np.all(np.linalg.norm(wr - cells[c], axis=1) < 0.45)
        d = np.linalg.norm(pin[:, None, :] - src[None, :, :], axis=2)
        a = np.sqrt(np.linalg.norm(cells[c][None, :] - src, axis=1)[None, :] / np.maximum(d, 0.05))
        lone += np.any(a.max(1) > 2.5)
        far = np.linalg.norm(pin - cells[c], axis=1) > 0.45
        two += np.any((np.sort(a, axis=1)[:, 1:].sum(1) > 2.5) & far & (peak(pin, src, cells[c], w) > 2.5))
    print(f"    three cables, pulses that do not weaken with distance: {ok_flat} of {len(cells)} cells written alone")
    print(f"    three cables, weakening as 1 / sqrt(distance): a single pulse is above the threshold somewhere in the inner plate for {lone} targets; two pulses meeting away from the target are for {two}")
    # (c) added after the question "can this give a billion cells?": the real wave in a plane. A pulse from a point leaves a
    # wake: u(r, t) = (1 / pi) * integral_0^inf s(t - r - z^2) dz / sqrt(z^2 + 2 r) for the source s (the plane's own answer to
    # a point source, from memory; checked below against the wave equation).
    from scipy.ndimage import map_coordinates
    w = 0.2
    rg = np.arange(0.1, 2 * R + 0.5, 0.02)
    tg = np.arange(-1.5, 2 * R + 2.0, 0.04)
    zg = np.arange(0.0, np.sqrt(tg[-1] + 2.0), 0.002)
    def table(src_fn):
        U = np.zeros((len(rg), len(tg)))
        for a_ in range(0, len(tg), 25):
            arg = tg[a_:a_ + 25, None] - zg[None, :] ** 2
            sv = src_fn(arg)
            U[:, a_:a_ + 25] = (sv[None, :, :] / np.sqrt(zg[None, None, :] ** 2 + 2 * rg[:, None, None])).sum(2) * 0.002 / np.pi
        return U
    kinds = (("one-sided pulse (leaves a long wake)", lambda t: np.exp(-t * t / (2 * w * w))),
             ("pulse with as much below as above  ", lambda t: -t / w * np.exp(-t * t / (2 * w * w))))
    print(f"(c) the real wave in the plane (pulse width {w}); threshold between N - 1 pulses and N; cells written alone of 737:")
    for name, fn in kinds:
        U = table(fn)
        ir, it = 400, np.argmax(np.abs(U[400]))
        lap = (U[ir + 1, it - 1:it + 2] - 2 * U[ir, it - 1:it + 2] + U[ir - 1, it - 1:it + 2]) / 0.02 ** 2
        # in the variables (r, tau = t - r): u_tt = U_tautau, u_r = U_r - U_tau, u_rr = U_rr - 2 U_rtau + U_tautau
        Ut = (U[:, 2:] - U[:, :-2]) / 0.08
        Urt = (Ut[ir + 1, it - 1] - Ut[ir - 1, it - 1]) / 0.04
        Ur = (U[ir + 1, it] - U[ir - 1, it]) / 0.04
        Urr = (U[ir + 1, it] - 2 * U[ir, it] + U[ir - 1, it]) / 0.02 ** 2
        resid = -(Urr - 2 * Urt) - (Ur - Ut[ir, it - 1]) / rg[ir]
        scale = abs((U[ir, it + 1] - 2 * U[ir, it] + U[ir, it - 1]) / 0.04 ** 2)
        pk = np.abs(U).max(1)
        late = np.abs(U[400, np.argmin(np.abs(tg - 20 * w))]) / pk[400]
        print(f"    {name}: left over in the wave equation {abs(resid) / scale:.3f} of the largest term; the wake 20 pulse widths behind the front is {late:.3f} of the peak")
        tpk = tg[np.argmax(np.abs(U), axis=1)]
        sgn = np.sign(U[np.arange(len(rg)), np.argmax(np.abs(U), axis=1)])
        def field(d, t):                                             # the field at the distance d at the time t - d after the front
            return map_coordinates(U, [(d - rg[0]) / 0.02, (t - tg[0]) / 0.04], order=1, mode="nearest") * (t > tg[0])
        for N in (3, 4, 6):
            src = cables(N)
            dp = np.linalg.norm(pin[:, None, :] - src[None, :, :], axis=2)
            ok = 0
            for c in range(len(cells)):
                dc = np.linalg.norm(cells[c][None, :] - src, axis=1)
                A = sgn[np.round((dc - rg[0]) / 0.02).astype(int)] / np.interp(dc, rg, pk)
                T0 = np.interp(dc, rg, tpk)                          # each cable's peak comes to the target at the time 0
                arr = dp - dc[None, :]                               # when each cable's peak comes to each point
                cand = [arr[:, a_] for a_ in range(N)] + [np.zeros(len(pin))]
                for a_ in range(N):
                    for b_ in range(a_ + 1, N):
                        cand.append((arr[:, a_] + arr[:, b_]) / 2)
                best = np.zeros(len(pin))
                for t in cand:
                    tot = np.zeros(len(pin))
                    for a_ in range(N):
                        tot += A[a_] * field(dp[:, a_], t - arr[:, a_] + T0[a_])
                    best = np.maximum(best, np.abs(tot))
                wr = pin[best > N - 0.5]
                ok += len(wr) > 0 and np.all(np.linalg.norm(wr - cells[c], axis=1) < 0.45)
            print(f"        {N} cables: {ok}", flush=True)
    # (d) shorter pulses on the same plate (the pulse keeping its shape, as in (b)); 4 cables; 40 targets spread over the plate
    print("(d) shorter pulses, 4 cables: targets written alone (all that is written lies within 3 pulse widths), of 40; width of the spot; cells of two pulse widths that fit")
    src = cables(4)
    for w in (0.1, 0.05, 0.025):
        g2 = np.arange(-0.8 * R, 0.8 * R, w / 2)
        X2, Y2 = np.meshgrid(g2, g2, indexing="ij")
        m2 = X2 ** 2 + Y2 ** 2 < (0.8 * R) ** 2
        P2 = np.stack([X2[m2], Y2[m2]], 1)
        ok, size = 0, []
        for c in range(0, len(cells), 19)[:40]:
            b = np.concatenate([peak(P2[q:q + 200000], src, cells[c], w) for q in range(0, len(P2), 200000)])
            wr = P2[b > 3.5]
            al = len(wr) > 0 and np.all(np.linalg.norm(wr - cells[c], axis=1) < 3 * w)
            ok += al
            if al:
                size.append(2 * np.sqrt(len(wr) * (w / 2) ** 2 / np.pi))
        print(f"    pulse width {w:5.3f}: {ok} of 40; spot {np.mean(size) if size else float('nan'):.3f}; cells that fit: {np.pi * (0.8 * R) ** 2 / (2 * w) ** 2:.0f}", flush=True)
    # (e) how well the pulses must be timed and sized
    rng = np.random.default_rng(89)
    print("(e) 4 cables, errors in timing (in pulse widths) and in size: share of the writes that reach the threshold at the target")
    for jit in (0.1, 0.2, 0.3, 0.5, 1.0):
        row = []
        for amp in (0.0, 0.05, 0.1):
            tot = ((1 + amp * rng.normal(size=(20000, 4))) * np.exp(-(jit * rng.normal(size=(20000, 4))) ** 2 / 2)).sum(1)
            row.append(f"{np.mean(tot > 3.5):.3f}")
        print(f"    timing error {jit:.1f}: " + "  ".join(row) + "   (size error 0, 5 %, 10 %)")


def isotope_effect():
    """H96: the isotope effect, and where it goes missing. In H73 the electrons attract each other (by
    way of the lattice) within w_D of the Fermi level, and T_c is w_D times a function of the
    attraction alone. The lattice's frequency goes as 1 / sqrt(M) (masses on springs), so
    T_c ~ M^(-a) with a = 1/2 exactly. Now add what H73 left out: the electrons also repel each other,
    with the strength mu, over the whole band, out to W >> w_D, and W does not know the ions' mass.
    The gap then has one value within w_D and another (of the other sign) outside, and T_c is where
    the two linear equations for them first have a solution. Predictions (derived here from those two
    equations, not taken from a book): the repulsion counts only as mu* = mu / (1 + mu ln(W / w_D)),
    less than mu because it is spread over a band the attraction does not reach; T_c = 1.13 w_D
    exp(-1 / (lam - mu*)); a metal can be a superconductor although mu > lam; and since mu* itself
    depends on w_D, a = (1/2) (1 - (mu* / (lam - mu*))^2): below 1/2, zero when mu* is half of lam, and
    negative beyond. Measured: mercury, read off the figure in HyperPhysics (Maxwell 1950; Reynolds
    et al. 1950)."""
    from scipy.integrate import quad
    from scipy.optimize import brentq
    def I(T, lo, hi):
        f = lambda x: np.tanh(x / (2 * T)) / x
        pts = sorted(p for p in (2 * T, 20 * T) if lo < p < hi)
        if lo == 0:
            return quad(f, 0, hi, points=pts or None, limit=400)[0]
        return quad(lambda y: np.tanh(np.exp(y) / (2 * T)), np.log(lo), np.log(hi), limit=400)[0]
    def Tc(lam, mu, wD, W):
        g = lambda T: I(T, 0, wD) * (lam - mu / (1 + mu * I(T, wD, W))) - 1
        if g(1e-12 * wD) < 0:
            return 0.0
        return brentq(g, 1e-12 * wD, 5 * wD, xtol=1e-18, rtol=1e-12)
    print("attraction lam   repulsion mu   W / w_D   mu*      T_c / w_D     1.13 exp(-1 / (lam - mu*))   a from T_c(M)   (1/2)(1 - (mu* / (lam - mu*))^2)")
    for lam, mu, W in ((0.3, 0.0, 100), (0.3, 0.1, 100), (0.3, 0.2, 100), (0.3, 0.3, 100), (0.3, 0.5, 100), (0.3, 1.0, 100),
                       (0.3, 0.3, 10), (0.3, 0.3, 1000), (0.4, 0.3, 100), (0.2, 0.3, 100), (0.2, 0.5, 1000)):
        ms = mu / (1 + mu * np.log(W))
        t0 = Tc(lam, mu, 1.0, W)
        if t0 == 0:
            print(f"{lam:5.2f}            {mu:4.2f}           {W:5d}     {ms:.4f}   no superconductor")
            continue
        e = 0.02
        a = 0.5 * (np.log(Tc(lam, mu, 1 + e, W)) - np.log(Tc(lam, mu, 1 - e, W))) / (np.log(1 + e) - np.log(1 - e))
        print(f"{lam:5.2f}            {mu:4.2f}           {W:5d}     {ms:.4f}   {t0:.4e}    {2 * np.exp(np.euler_gamma) / np.pi * np.exp(-1 / (lam - ms)):.4e}                   {a:+.4f}          {0.5 * (1 - (ms / (lam - ms)) ** 2):+.4f}", flush=True)
    A = np.array([198.0, 199.7, 200.6, 200.7, 202.0, 203.4])
    T = np.array([4.177, 4.161, 4.156, 4.150, 4.143, 4.126])          # read off the figure by eye, to about 0.002 K
    sl, ic = np.polyfit(np.log(A), np.log(T), 1)
    res = np.log(T) - (sl * np.log(A) + ic)
    err = np.sqrt(np.sum(res ** 2) / (len(A) - 2) / np.sum((np.log(A) - np.log(A).mean()) ** 2))
    print(f"mercury, six samples of mean mass 198 to 203.4: T_c from {T[0]} to {T[-1]} K; a = {-sl:.2f} +- {err:.2f} (straight-line fit of ln T_c against ln M)")
    r = np.sqrt(1 - 2 * (-sl)) if -sl < 0.5 else 0.0
    print(f"    in the model that a means mu* / (lam - mu*) = {r:.2f}")


def anomalous_moment():
    """H97: the electron's extra magnetism, alpha / 2 pi. A Dirac electron has g = 2 exactly (H46's
    equation). The electron that is measured has g = 2 (1 + a) with a = 0.00116: it sends out and
    takes back a quantum of its own field while the magnet acts on it. The rules for that give one
    integral over the loop's momentum. Here the matrix algebra is done numerically with the Dirac
    matrices themselves (no trace or contraction identities), and the momentum integral with the three
    denominators combined in the usual way (weights x, y, z that add up to 1; from memory, as is the
    integral of 1 / (l^2 - D)^3 = -i / (32 pi^2 D), which is checked below). The part of the result
    that looks like sigma^{mu nu} q_nu / 2m is picked out by a fit, at a small momentum transfer q.
    Predictions: that part is alpha / 2 pi times 1.0000 (Schwinger's number), the same for any mass
    (nothing in it knows the mass: the muon gets the same number); it is 0.15 % above the measured
    value for the electron, the rest being two and more quanta at a time."""
    from scipy import constants as C
    from scipy.integrate import quad
    alpha = C.alpha
    s0 = np.eye(2); sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1.0 + 0j, -1.0])
    Z = np.zeros((2, 2))
    g = [np.block([[s0, Z], [Z, -s0]]).astype(complex)] + [np.block([[Z, s_], [-s_, Z]]) for s_ in (sx, sy, sz)]
    eta = np.array([1.0, -1.0, -1.0, -1.0])
    for a_ in range(4):
        for b_ in range(4):
            assert np.allclose(g[a_] @ g[b_] + g[b_] @ g[a_], 2 * (eta[a_] if a_ == b_ else 0) * np.eye(4))
    slash = lambda v: sum(eta[m_] * v[m_] * g[m_] for m_ in range(4))
    sig = [[0.5j * (g[a_] @ g[b_] - g[b_] @ g[a_]) for b_ in range(4)] for a_ in range(4)]
    # the loop integral, turned to four ordinary dimensions: 2 pi^2 l^3 dl / (2 pi)^4 / (l^2 + D)^3 = 1 / (32 pi^2 D)
    chk = quad(lambda l: 2 * np.pi ** 2 * l ** 3 / (2 * np.pi) ** 4 / (l * l + 1.7) ** 3, 0, np.inf)[0]
    print(f"the loop integral for D = 1.7: {chk:.8f}; 1 / (32 pi^2 D) = {1 / (32 * np.pi ** 2 * 1.7):.8f}")
    zn, zw = np.polynomial.legendre.leggauss(48)
    zn, zw = (zn + 1) / 2, zw / 2
    def F2(m, qz):
        E = np.sqrt(m * m + qz * qz / 4)
        p = np.array([E, 0, 0, -qz / 2]); pp = np.array([E, 0, 0, qz / 2]); q = pp - p
        q2 = -qz * qz
        us = [(slash(p) + m * np.eye(4)) @ np.eye(4)[:, s_] for s_ in (0, 1)]
        ubs = [((slash(pp) + m * np.eye(4)) @ np.eye(4)[:, s_]).conj() @ g[0] for s_ in (0, 1)]
        sand = lambda M: np.array([ub @ M @ u for ub in ubs for u in us])
        b1 = np.concatenate([sand(g[m_]) for m_ in range(4)])
        b2 = np.concatenate([sand(sum(1j * sig[m_][n_] * eta[n_] * q[n_] for n_ in range(4)) / (2 * m)) for m_ in range(4)])
        b3 = np.concatenate([q[m_] * sand(np.eye(4)) for m_ in range(4)])
        B = np.stack([b1, b2, b3], 1)
        tot, worst = 0.0, 0.0
        for z, wz in zip(zn, zw):                                   # z: the photon's weight
            for t, wt in zip(zn, zw):
                x, y = (1 - z) * t, (1 - z) * (1 - t)
                a1 = -y * q + z * p                                 # the electron's momentum before the magnet acts, after the shift
                a2 = (1 - y) * q + z * p                            # and after
                N = [sum(eta[n_] * g[n_] @ (slash(a2) + m * np.eye(4)) @ g[m_] @ (slash(a1) + m * np.eye(4)) @ g[n_] for n_ in range(4)) for m_ in range(4)]
                rhs = np.concatenate([sand(N[m_]) for m_ in range(4)])
                co, *_ = np.linalg.lstsq(B, rhs, rcond=None)
                worst = max(worst, np.linalg.norm(B @ co - rhs) / np.linalg.norm(rhs))
                D = (1 - z) ** 2 * m * m - x * y * q2
                tot += wz * wt * (1 - z) * co[1].real / D
        return -alpha / (4 * np.pi) * tot, worst
    print("mass      momentum transfer / mass   part like sigma q / 2m, over alpha / 2 pi   worst misfit of the three forms")
    for m, qz in ((1.0, 0.001), (1.0, 0.1), (1.0, 1.0), (1.0, 3.0), (206.768, 0.2068), (0.01, 0.00001)):
        f, wst = F2(m, qz)
        print(f"{m:8.3f}  {qz / m:8.4f}                   {f / (alpha / (2 * np.pi)):.6f}                                   {wst:.1e}", flush=True)
    ae, amu = C.physical_constants["electron mag. mom. anomaly"], C.physical_constants["muon mag. mom. anomaly"]
    a1 = alpha / (2 * np.pi)
    print(f"alpha / 2 pi = {a1:.10f}")
    print(f"measured, electron: {ae[0]:.10f} (CODATA, from scipy): alpha / 2 pi is {(a1 / ae[0] - 1) * 100:+.3f} % off")
    print(f"measured, muon:     {amu[0]:.10f}: alpha / 2 pi is {(a1 / amu[0] - 1) * 100:+.3f} % off")
    a2 = a1 - 0.328478965 * (alpha / np.pi) ** 2
    print(f"with the next term, -0.328479 (alpha / pi)^2 (the coefficient from memory, not computed here): {a2:.10f}, {(a2 / ae[0] - 1) * 1e6:+.1f} parts in a million off the electron's")


def block_3d(echo_only=None):
    """H98: the same in a block. Asked after H95: what about a square block of steel or aluminium, in
    three dimensions? In a metal the wave has to be sound (the metal screens electric fields out). In
    space a pulse from a point is a shell that keeps its shape exactly (no wake, unlike the plane) and
    falls as 1 / distance. Predictions, written before the run: four shells meet in one point (three
    differences of arrival time fix a point in space), so four senders are the least and, as the
    plane needed one more than the least (H95), five or six write every cell alone, with a threshold
    between N - 1 pulses and N; the number of cells is the volume over the pulse's width cubed; the
    block's own faces send the shells back, and those echoes spoil some of the writing unless they are
    absorbed or counted in.
    Senders on the block's surface; each one's size set so that all arrive equal at the target.
    (A first run, with targets and the search over the inner 0.8 of the block, wrote no target alone
    for 3, 4 or 5 senders: with 1 / distance the nearest sender's pulse alone passes the threshold in
    a zone round it. The run below therefore uses the middle half of the block and reports that zone
    separately.)"""
    L, w = 10.0, 0.2
    h = L / 2
    corners = np.array([[sx, sy, sz] for sx in (-h, h) for sy in (-h, h) for sz in (-h, h)])
    faces = np.array([[h, 0, 0], [-h, 0, 0], [0, h, 0], [0, -h, 0], [0, 0, h], [0, 0, -h]])
    sets = {"3 (corners)": corners[[0, 3, 5]], "4 (every other corner)": corners[[0, 3, 5, 6]], "5 (those and one face)": np.vstack([corners[[0, 3, 5, 6]], faces[:1]]),
            "6 (the faces' middles)": faces, "8 (all corners)": corners}
    rng = np.random.default_rng(97)
    targets = rng.uniform(-0.23 * L, 0.23 * L, size=(40, 3))
    def peak(P, src, tgt, w, mirror=False, strength=1.0):
        dt_ = np.linalg.norm(tgt[None, :] - src, axis=1)
        S, A0, T0 = [src], [dt_], [dt_]
        if mirror:                                                   # each face sends every shell back once: a sender behind the mirror
            for ax in range(3):
                for sgn in (-1, 1):
                    im = src.copy(); im[:, ax] = 2 * sgn * h - im[:, ax]
                    keep = np.abs(src[:, ax] - sgn * h) > 1e-9       # a sender on that face is its own image there
                    S.append(im[keep]); A0.append(strength * dt_[keep]); T0.append(dt_[keep])
        S, A0, T0 = np.vstack(S), np.concatenate(A0), np.concatenate(T0)
        d = np.linalg.norm(P[:, None, :] - S[None, :, :], axis=2)
        a = A0[None, :] / np.maximum(d, 0.05)
        tau = d - T0[None, :]
        N = len(src)
        cand = [tau[:, j] for j in range(tau.shape[1])] + [np.zeros(len(P))]
        if not mirror:
            for i in range(N):
                for j in range(i + 1, N):
                    cand.append((tau[:, i] + tau[:, j]) / 2)
                    cand.append((a[:, i] * tau[:, i] + a[:, j] * tau[:, j]) / (a[:, i] + a[:, j]))
            cand.append((a * tau).sum(1) / a.sum(1))
        best = np.zeros(len(P))
        for t in cand:
            best = np.maximum(best, (a * np.exp(-(t[:, None] - tau) ** 2 / (2 * w * w))).sum(1))
        return best
    def scan(src, step, w, mirror, strength=1.0):
        g1 = np.arange(-0.25 * L, 0.25 * L + 1e-9, step)
        P = np.stack(np.meshgrid(g1, g1, g1, indexing="ij"), -1).reshape(-1, 3)
        ok, size, lone, pair = 0, [], 0, 0
        for tgt in targets:
            dd = np.linalg.norm(P[:, None, :] - src[None, :, :], axis=2)
            aa = np.linalg.norm(tgt[None, :] - src, axis=1)[None, :] / dd
            lone += np.any(aa.max(1) > len(src) - 0.5)
            Pt = np.vstack([P, tgt[None, :] + step / 4 * np.stack(np.meshgrid(*[np.arange(-8, 9)] * 3, indexing="ij"), -1).reshape(-1, 3)])
            b = np.concatenate([peak(Pt[q:q + 60000], src, tgt, w, mirror, strength) for q in range(0, len(Pt), 60000)])
            wr = Pt[b > len(src) - 0.5]
            al = len(wr) > 0 and np.all(np.linalg.norm(wr - tgt, axis=1) < 0.45)
            ok += al
            if al:
                fine = wr[np.linalg.norm(wr - tgt, axis=1) < 0.45]
                size.append(2 * np.max(np.linalg.norm(fine - tgt, axis=1)))
        return ok, (np.mean(size) if size else float("nan")), lone
    if echo_only is not None:                                        # used by H101: the echoes at a share of their strength
        return {name: [scan(sets[name], 0.2, 0.3, True, s_)[0] for s_ in echo_only] for name in ("5 (those and one face)", "8 (all corners)")}
    print(f"block of side {L}, pulse width {w}; 40 targets at random in the inner part; threshold between N - 1 pulses and N")
    print("senders                  targets written alone (middle half, faces that swallow)   width of the spot   targets for which one pulse alone passes the threshold there   with each face sending the shells back once")
    for name, src in sets.items():
        ok, sz, lone = scan(src, 0.1, w, False)
        okm = scan(src, 0.2, 0.3, True)[0] if len(src) >= 4 else float("nan")
        print(f"{name:24s} {ok:3d} of 40                                                 {sz:.2f}                {lone:3d}                                                            {okm} of 40 (pulse width 0.3, coarser grid)", flush=True)
    far = np.linalg.norm(corners[0] - np.array([-0.23 * L] * 3)), np.linalg.norm(corners[0] - np.array([0.23 * L] * 3))
    print(f"    from a corner the targets are between {far[0]:.1f} and {far[1]:.1f} away, the middle half between {np.sqrt(3) * 0.25 * L:.1f} and {np.sqrt(3) * 0.75 * L:.1f}")
    print(f"cells of two pulse widths in the middle half: {(0.5 * L / (2 * w)) ** 3:.0f}; a block whose middle half has 1000 such cells on each side holds 10^9")
    for name, c, pulse in (("steel", 5900.0, None), ("aluminium", 6300.0, None)):
        p = 0.1 / 1000                                               # cells of 0.1 mm in a block of 10 cm
        print(f"    {name}: sound at {c:.0f} m/s (from memory); cells of 0.1 mm need pulses of {p / 2 / c * 1e9:.0f} ns and timing to about {p / 2 / c * 1e9 * 0.3:.0f} ns; one crossing of 10 cm takes {0.1 / c * 1e6:.0f} microseconds")


def waves_in_metal():
    """H99: electric pulses inside a conductor. Asked after H98: the block conducts, and the thought
    was waves in the metal itself colliding to set the data. In a conductor the field obeys
    u_tt + g u_t = c^2 u_xx with g = conductivity / epsilon_0: the charges move to cancel the field.
    Predictions: (a) two pulses sent in from the two ends of a line of length L meet in the middle
    with the height 2 when g = 0; as g L / c grows they arrive weaker and broader, and beyond
    g L / c of a few the largest field anywhere inside is next to the ends and the middle is the
    weakest place: a threshold is then reached at the surface first and never at the meeting place;
    (b) for a real metal g L / c is about 10^9 for 10 cm; a field swinging at the frequency f reaches
    in only the depth sqrt(2 / (mu_0 conductivity 2 pi f)), micrometres at a gigahertz, and to reach 5 cm
    the swing must be slower than about a hertz, by which time it is a slow seeping (H82's eddy
    currents) with nothing sharp to meet."""
    from scipy import constants as C
    n = 2000
    dx = 1.0 / n
    dt = 0.5 * dx
    x = np.linspace(0, 1, n + 1)
    w = 0.02
    print("(a) two pulses (width 0.02 L) driven in at the two ends; the largest field reached at each place, in units of the drive:")
    print("    g L / c    at 0.1 L    0.2 L      0.3 L      0.4 L      0.5 L (meeting)   middle / (0.4 L)   width of the pulse on arrival / at the start")
    for g in (0.0, 1.0, 3.0, 10.0, 30.0, 100.0, 1000.0):
        u, uo = np.zeros(n + 1), np.zeros(n + 1)
        best = np.zeros(n + 1)
        mid = []
        T = 1.2 if g <= 10 else min(1.2 + 0.05 * g, 30.0)
        for step in range(int(T / dt)):
            t = (step + 1) * dt
            un = np.zeros(n + 1)
            un[1:-1] = (2 * u[1:-1] - (1 - g * dt / 2) * uo[1:-1] + dt * dt * (u[2:] - 2 * u[1:-1] + u[:-2]) / dx ** 2) / (1 + g * dt / 2)
            un[0] = un[-1] = np.exp(-(t - 5 * w) ** 2 / (2 * w * w))
            uo, u = u, un
            best = np.maximum(best, np.abs(u))
            if step % 4 == 0:
                mid.append(u[n // 2])
        mid = np.array(mid)
        wid = np.sum(mid > 0.5 * mid.max()) * 4 * dt / (2 * np.sqrt(2 * np.log(2)) * w) if mid.max() > 0 else float("nan")
        v = [best[int(f * n)] for f in (0.1, 0.2, 0.3, 0.4, 0.5)]
        print(f"    {g:7.1f}    " + "   ".join(f"{q:.2e}" for q in v) + f"          {v[4] / v[3] if v[3] > 0 else float('nan'):.3f}              {wid:.1f}", flush=True)
    print("(b) real metals (conductivity of copper fetched earlier, 5.96e7 S/m; aluminium 3.5e7 and steel 6e6 with a magnetic factor 100 from memory):")
    print("    metal       g = conductivity / epsilon_0 (1/s)   g L / c for L = 10 cm   depth reached at 1 kHz   1 MHz        1 GHz        frequency that reaches 5 cm")
    for name, sig, mur in (("copper", 5.96e7, 1.0), ("aluminium", 3.5e7, 1.0), ("steel", 6.0e6, 100.0)):
        d = lambda f: np.sqrt(2 / (C.mu_0 * mur * sig * 2 * np.pi * f))
        f5 = 2 / (C.mu_0 * mur * sig * 2 * np.pi * 0.05 ** 2)
        print(f"    {name:10s}  {sig / C.epsilon_0:.2e}                             {sig / C.epsilon_0 * 0.1 / C.c:.1e}                 {d(1e3) * 1e3:.2f} mm                  {d(1e6) * 1e6:.1f} um      {d(1e9) * 1e6:.2f} um      {f5:.3f} Hz")


def one_cable_echoes(quick=False):
    """H100: one cable and the plate's own echoes. H95 needed four cables because each sends one pulse.
    If the plate's edges send everything back (a closed plate, nothing swallowed), one cable's signal
    reaches every point by thousands of paths. Send a pulse from the target, record at the cable what
    arrives over a time T, and play that recording backwards from the cable: every path is then
    retraced and all arrive at the target together (the idea is from memory: time reversal, done with
    sound in a silicon wafer by Fink and others; nothing fetched). Predictions: the played-back signal
    piles up at the target at one moment, in a spot half a wavelength across; the height of that peak
    over the field elsewhere grows as the square root of the recording time (more paths, each adding
    in step at the target and out of step elsewhere), so a long enough recording writes one cell
    alone with ONE cable; an irregular plate does better than a regular one.
    The wave equation on a grid, a plate 1 by 0.83 with a round hole (so that paths scatter), edges
    that send everything back."""
    dx = 0.005
    dt = 0.5 * dx
    nx, ny = 200, 166
    X, Y = np.meshgrid(np.arange(nx) * dx, np.arange(ny) * dx, indexing="ij")
    wall = np.zeros((nx, ny), bool)
    wall[0, :] = wall[-1, :] = wall[:, 0] = wall[:, -1] = True
    hole = (X - 0.62) ** 2 + (Y - 0.33) ** 2 < 0.15 ** 2
    w = 0.012
    src_fn = lambda t: -(t - 5 * w) / w * np.exp(-(t - 5 * w) ** 2 / (2 * w * w))
    S = (30, 120)
    rng = np.random.default_rng(101)
    def run(closed, emit_at, signal, steps, listen=None, track=False):
        blocked = wall | hole if closed else wall
        u, uo = np.zeros((nx, ny)), np.zeros((nx, ny))
        rec = np.zeros((steps, len(listen) if listen else 1)); best = np.zeros((nx, ny)); snap = None; top = 0.0
        signal = np.asarray(signal).reshape(len(signal), -1)
        for k in range(steps):
            un = 2 * u - uo
            un[1:-1, 1:-1] += dt * dt / dx ** 2 * (u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2] - 4 * u[1:-1, 1:-1])
            if k < len(signal):
                for e_, pos in enumerate(emit_at):
                    un[pos] += signal[k, e_]
            un[blocked] = 0.0
            uo, u = u, un
            if listen is not None:
                rec[k] = [u[pos] for pos in listen]
            if track:
                a = np.abs(u)
                np.maximum(best, a, out=best)
                if a[track] > top:
                    top, snap = a[track], u.copy()
        return rec, best, snap
    print(f"plate {nx * dx:.2f} by {ny * dx:.2f}, wavelength about {2 * np.pi * w:.3f}; one cable at ({S[0] * dx:.2f}, {S[1] * dx:.2f}); 4 targets")
    print("plate                 recording time (crossings)   peak at the target / largest field elsewhere at any time   / root mean square elsewhere at that moment   width of the spot (wavelengths)   targets written alone (threshold at 0.75 of the peak)")
    targets = []
    while len(targets) < 4:
        t_ = (int(rng.integers(20, nx - 20)), int(rng.integers(20, ny - 20)))
        if not hole[t_] and np.hypot(X[t_] - 0.62, Y[t_] - 0.33) > 0.2 and np.hypot((t_[0] - S[0]) * dx, (t_[1] - S[1]) * dx) > 0.25:
            targets.append(t_)
    for closed, name in ((True, "with the round hole "), (False, "plain rectangle     ")):
        for Trec in ((2, 8) if quick else (2, 8, 32, 96)):
            steps = int(Trec / dt)
            r1, r2, wid, ok = [], [], [], 0
            for T_ in targets:
                rec, _, _ = run(closed, [T_], src_fn(np.arange(400) * dt), steps, listen=[S])
                back = rec[::-1] / np.abs(rec).max()
                _, best, snap = run(closed, [S], back, steps + 200, track=T_)
                peak = best[T_]
                away = (np.hypot(X - X[T_], Y - Y[T_]) > 0.05) & (np.hypot(X - X[S], Y - Y[S]) > 0.1)
                r1.append(peak / best[away].max())
                r2.append(peak / np.sqrt(np.mean(snap[away & ~(hole if closed else wall)] ** 2)))
                line = np.abs(snap[:, T_[1]])
                i0 = T_[0]
                lo = i0 - np.argmax(line[i0::-1] < 0.5 * line[i0]); hi = i0 + np.argmax(line[i0:] < 0.5 * line[i0])
                wid.append((hi - lo) * dx / (2 * np.pi * w))
                ok += best[away].max() < 0.75 * peak
            print(f"{name}  {Trec:4d}                         {np.mean(r1):.2f}                                                        {np.mean(r2):5.1f}                                         {np.mean(wid):.2f}                              {ok} of 4", flush=True)
    # added after the run: more cables, each playing its own recording backwards (recording time 8 crossings, the plate with the hole)
    print("several cables, recording time 8: cables   peak / largest elsewhere at any time   / root mean square elsewhere at that moment   (sqrt(N) times the first)   written alone")
    more = [S, (170, 30), (40, 30), (100, 150)]
    first = None
    for N in (1, 2, 4):
        steps = int(8 / dt)
        r1, r2, ok = [], [], 0
        for T_ in targets:
            rec, _, _ = run(True, [T_], src_fn(np.arange(400) * dt), steps, listen=more[:N])
            back = rec[::-1] / np.abs(rec).max()
            _, best, snap = run(True, more[:N], back, steps + 200, track=T_)
            peak = best[T_]
            away = np.hypot(X - X[T_], Y - Y[T_]) > 0.05
            for c_ in more[:N]:
                away &= np.hypot(X - X[c_], Y - Y[c_]) > 0.1
            r1.append(peak / best[away].max())
            r2.append(peak / np.sqrt(np.mean(snap[away & ~hole] ** 2)))
            ok += best[away].max() < 0.75 * peak
        first = first or np.mean(r2)
        print(f"                                          {N}        {np.mean(r1):.2f}                                   {np.mean(r2):5.1f}                                          {first * np.sqrt(N):5.1f}                     {ok} of 4", flush=True)


def matched_walls():
    """H101: can the walls be earthed, as a Faraday cage, to be rid of the echoes? Predictions: (a) no:
    a line that ends in a resistance R sends back the share (R - Z) / (R + Z) of a pulse, Z being the
    line's own sqrt(L / C); earthed is R = 0, which sends everything back, upside down; open sends
    everything back upright; only R = Z swallows the pulse; (b) a wall matched in that way swallows
    only what comes straight at it: at the angle theta from straight on it sends back
    (1 - cos theta) / (1 + cos theta) (derived here from the wall's condition u_t + c u_x = 0);
    (c) in the block of H98 the echoes need not be gone, only weak: with each echo at a tenth of its
    strength every target is written alone again."""
    n = 2000
    dx = 1.0 / n
    dt = 0.5 * dx
    xs = np.arange(n + 1) * dx
    w = 0.02
    print("(a) a line ending in a resistance R (Z = 1): pulse sent back / pulse sent, at a point half-way")
    print("    R / Z        measured     (R - Z) / (R + Z)")
    for R in (0.0, 0.1, 0.5, 1.0, 2.0, 10.0, np.inf):
        V = np.exp(-(xs - 0.3) ** 2 / (2 * w * w))
        I = np.exp(-(xs[:-1] + dx / 2 - 0.3 - dt / 2) ** 2 / (2 * w * w))       # a pulse moving to the right: I = V / Z
        inc, ref = 0.0, 0.0
        for step in range(int(1.3 / dt)):
            V[1:-1] -= dt / dx * (I[1:] - I[:-1])
            a = 2 * dt / dx
            V[0] = 0.0
            if R == 0:
                V[-1] = 0.0
            elif np.isinf(R):
                V[-1] += a * I[-1]
            else:
                V[-1] = (V[-1] * (1 - a / (2 * R)) + a * I[-1]) / (1 + a / (2 * R))
            I -= dt / dx * (V[1:] - V[:-1])
            t = (step + 1) * dt
            v = V[n // 2]
            if t < 0.45:
                inc = max(inc, abs(v))
            elif 0.8 < t < 1.25 and abs(v) > abs(ref):
                ref = v
        pred = 1.0 if np.isinf(R) else (R - 1) / (R + 1)
        print(f"    {R:8.1f}     {ref / inc:+.4f}      {pred:+.4f}", flush=True)
    print("(b) a wall matched for what comes straight at it, met at an angle: share sent back")
    print("    angle (degrees)   measured   (1 - cos) / (1 + cos)")
    om = 60.0
    n2 = 6000
    dx2 = 12.0 / n2
    dt2 = 0.5 * dx2
    x2 = np.arange(n2 + 1) * dx2
    mur = (dt2 - dx2) / (dt2 + dx2)
    for deg in (0, 30, 45, 60, 75):
        th = np.radians(deg)
        kx, ky = om * np.cos(th), om * np.sin(th)
        vg = np.cos(th)
        env = lambda s: np.exp(-(s - 8.0) ** 2 / (2 * 0.6 ** 2))
        u = env(x2) * np.exp(1j * kx * x2)
        uo = env(x2 + vg * dt2) * np.exp(1j * (kx * x2 + om * dt2))
        inc, ref = 0.0, 0.0
        T = 8.0 / vg
        for step in range(int(T / dt2)):
            un = np.zeros(n2 + 1, complex)
            un[1:-1] = 2 * u[1:-1] - uo[1:-1] + dt2 * dt2 * ((u[2:] - 2 * u[1:-1] + u[:-2]) / dx2 ** 2 - ky * ky * u[1:-1])
            un[-1] = u[-2] + mur * (un[-2] - u[-1])
            un[0] = u[1] + mur * (un[1] - u[0])
            uo, u = u, un
            t = (step + 1) * dt2
            v = abs(u[int(10.0 / dx2)])
            if t < 3.5 / vg:
                inc = max(inc, v)
            elif t > 4.5 / vg:
                ref = max(ref, v)
        print(f"    {deg:3d}               {ref / inc:.4f}     {(1 - np.cos(th)) / (1 + np.cos(th)):.4f}", flush=True)
    print("(c) the block of H98 with each face sending back a share of every shell: targets written alone, of 40")
    strengths = (1.0, 0.3, 0.1, 0.03)
    res = block_3d(echo_only=strengths)
    print("    senders                  echo at " + "   ".join(f"{s_:.2f}" for s_ in strengths))
    for name, row in res.items():
        print(f"    {name:24s}         " + "     ".join(f"{r_:2d}" for r_ in row))


def drain_the_pool():
    """H102: emptying the pool. Asked after H101: what is left after the pulses have met sloshes about
    like waves in a pool; can it be emptied to earth? An earthed wall sends everything back (H101),
    so the drain has to be a matched one (earth through a resistance equal to the wave's own).
    Predictions, written before the run: with the whole edge earthed the energy stays for ever; with
    matched drains along the length D of the edge it dies as exp(-t / tau), tau = pi A / (c a D),
    where A is the plate's area and a the share a matched wall swallows averaged over the angles at
    which waves in a pool meet a wall (computed below from H101's formula); so a tenth of the edge
    empties the pool ten times more slowly than the whole edge, and the wait between two writes is a
    few tau. (The rule is the one for the dying of sound in a room, in two dimensions; derived here:
    a wave in a pool meets the edge c P / (pi A) times a second.)"""
    from scipy.integrate import quad
    dx = 0.005
    dt = 0.5 * dx
    nx, ny = 200, 166
    X, Y = np.meshgrid(np.arange(nx) * dx, np.arange(ny) * dx, indexing="ij")
    hole = (X - 0.62) ** 2 + (Y - 0.33) ** 2 < 0.15 ** 2
    area = (~hole).sum() * dx * dx
    alpha = quad(lambda th: (1 - ((1 - np.cos(th)) / (1 + np.cos(th))) ** 2) * np.cos(th), 0, np.pi / 2)[0]
    print(f"plate 1.00 by 0.83 with a round hole, area {area:.3f}, edge {2 * (nx + ny) * dx:.2f}; a matched wall swallows {alpha:.3f} of what meets it, averaged over the angles")
    w = 0.012
    mur = (dt - dx) / (dt + dx)
    # the edge as one line of cells, in order round the plate
    edge = [(i, 0) for i in range(nx)] + [(nx - 1, j) for j in range(ny)] + [(i, ny - 1) for i in range(nx - 1, -1, -1)] + [(0, j) for j in range(ny - 1, -1, -1)]
    print("share of the edge with drains   tau measured   pi A / (c a D)   time until the echoes are below 0.3 of their size")
    for share, T in ((0.0, 12.0), (0.05, 60.0), (0.1, 40.0), (0.25, 20.0), (0.5, 12.0), (1.0, 8.0)):
        drain = np.zeros((nx, ny), bool)
        if share > 0:
            seg = 20
            for q, (i, j) in enumerate(edge):
                if ((q // seg) * share) % 1.0 + share > 1.0 - 1e-9 or share == 1.0:
                    drain[i, j] = True
        D = drain.sum() * dx
        u, uo = np.zeros((nx, ny)), np.zeros((nx, ny))
        ts, Es = [], []
        for k in range(int(T / dt)):
            t = k * dt
            un = 2 * u - uo
            un[1:-1, 1:-1] += dt * dt / dx ** 2 * (u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2] - 4 * u[1:-1, 1:-1])
            if k < 400:
                un[40, 100] += -(t - 5 * w) / w * np.exp(-(t - 5 * w) ** 2 / (2 * w * w))
            un[hole] = 0.0
            b0, b1, b2, b3 = un[0, :].copy(), un[-1, :].copy(), un[:, 0].copy(), un[:, -1].copy()
            m0 = u[1, :] + mur * (un[1, :] - u[0, :]); m1 = u[-2, :] + mur * (un[-2, :] - u[-1, :])
            m2 = u[:, 1] + mur * (un[:, 1] - u[:, 0]); m3 = u[:, -2] + mur * (un[:, -2] - u[:, -1])
            un[0, :] = np.where(drain[0, :], m0, 0.0); un[-1, :] = np.where(drain[-1, :], m1, 0.0)
            un[:, 0] = np.where(drain[:, 0], m2, 0.0); un[:, -1] = np.where(drain[:, -1], m3, 0.0)
            if k % 40 == 0 and k > 400:
                E = np.sum(((un - u) / dt) ** 2) + np.sum(((un[1:, :] - un[:-1, :]) / dx) ** 2) + np.sum(((un[:, 1:] - un[:, :-1]) / dx) ** 2)
                ts.append(t); Es.append(E)
            uo, u = u, un
        ts, Es = np.array(ts), np.array(Es)
        if share == 0:
            print(f"    0 (all earthed)             energy at the end / at the start: {Es[-1] / Es[0]:.4f}")
            continue
        m = (ts > 1.0) & (Es > 1e-6 * Es[0])
        sl = np.polyfit(ts[m], np.log(Es[m]), 1)[0]
        tau = -1 / sl
        print(f"    {share:4.2f} (length {D:.2f})          {tau:6.3f}         {np.pi * area / (alpha * D):6.3f}           {tau * 2 * np.log(1 / 0.3):.2f} crossings", flush=True)
    a3 = quad(lambda th: (1 - ((1 - np.cos(th)) / (1 + np.cos(th))) ** 2) * np.cos(th) * np.sin(th), 0, np.pi / 2)[0] * 2
    for name, c in (("aluminium", 6300.0),):
        V, S = 1e-3, 0.06
        for sh in (1.0, 0.1):
            tau3 = 4 * V / (c * a3 * S * sh)
            print(f"a block of {name} 10 cm on a side, sound at {c:.0f} m/s (from memory), matched backing on {sh:.0%} of its faces: tau = 4 V / (c a S) = {tau3 * 1e6:.0f} microseconds (the rule for a room, from memory; a = {a3:.3f}); echoes below 0.3 after {tau3 * 2 * np.log(1 / 0.3) * 1e6:.0f} microseconds, so {1 / (tau3 * 2 * np.log(1 / 0.3)):.0f} writes a second")


def funnel():
    """H103: walls shaped as a funnel into a cable that leads away. Asked after H102. Predictions,
    written before the run: (a) for a wave that comes straight down a wide channel, a sudden narrowing
    to a fifth of the width sends most of it back (at most the 39 % of the wave's energy that lies in
    the middle fifth can pass); a funnel that narrows over ten wavelengths lets nearly all of it into
    the narrow channel (less than 5 % back); and if the narrow channel is under half a wavelength wide
    (its walls earthed) nothing passes however gentle the funnel; (b) for the waves that slosh about
    in the closed plate of H102, coming from all sides, a funnel with a mouth of 0.5 leading into a
    channel of 0.1 empties the pool no faster than a plain drain of 0.1 would, and far more slowly
    than a drain of 0.5: only waves within sin(angle) < 0.1 / 0.5 of straight on can be squeezed into
    the narrow channel, the rest are turned round inside the funnel and come out again."""
    dx = 0.005
    dt = 0.5 * dx
    mur = (dt - dx) / (dt + dx)
    lam = 0.075
    kx = 2 * np.pi / lam
    print(f"(a) a wave straight down a channel 0.5 wide (wavelength {lam}); share of its energy that comes back")
    print("    narrow channel   funnel's length (wavelengths)   energy sent back   energy in or through the narrow channel")
    nx, ny = 800, 104
    xg = np.arange(nx) * dx
    yg = (np.arange(ny) - ny // 2) * dx
    Xa, Ya = np.meshgrid(xg, yg, indexing="ij")
    def energy(un, u, m):
        return (np.sum(((un - u) / dt) ** 2 * m) + np.sum((((un[1:, :] - un[:-1, :]) / dx) ** 2) * m[1:, :]) + np.sum((((un[:, 1:] - un[:, :-1]) / dx) ** 2) * m[:, 1:]))
    for W1, Lt in ((0.1, 0.0), (0.1, 1.0), (0.1, 3.0), (0.1, 10.0), (0.1, 20.0), (0.03, 10.0)):
        Ltx = Lt * lam
        half = np.where(Xa < 2.0, 0.25, np.where(Xa < 2.0 + Ltx, 0.25 - (0.25 - W1 / 2) * (Xa - 2.0) / max(Ltx, 1e-9), W1 / 2))
        inside = np.abs(Ya) < half
        om = np.sqrt(kx ** 2 + (np.pi / 0.5) ** 2)
        vg = kx / om
        f = lambda t: np.exp(-(Xa - 1.0 - vg * t) ** 2 / (2 * 0.15 ** 2)) * np.cos(kx * Xa - om * t) * np.cos(np.pi * Ya / 0.5) * inside
        u, uo = f(0.0), f(-dt)
        left = (Xa < 1.95)
        E0 = None
        steps = int((2.2 + Ltx) / dt)
        for k in range(steps):
            un = 2 * u - uo
            un[1:-1, 1:-1] += dt * dt / dx ** 2 * (u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2] - 4 * u[1:-1, 1:-1])
            un[-1, :] = u[-2, :] + mur * (un[-2, :] - u[-1, :])
            un[0, :] = u[1, :] + mur * (un[1, :] - u[0, :])
            un[~inside] = 0.0
            if k == 0:
                E0 = energy(un, u, np.ones_like(u))
            if k == steps - 1:
                Eb = energy(un, u, left * 1.0)
            uo, u = u, un
        print(f"    {W1:.2f}             {Lt:5.1f}                           {Eb / E0:.3f}              {1 - Eb / E0:.3f}", flush=True)
    print("(b) the closed plate of H102, earthed all round but for one opening in the right-hand wall; time for the pool to empty")
    print("    opening                                              tau measured (crossings)")
    nx0, ny = 200, 166
    ext = 130
    nx = nx0 + ext
    X, Y = np.meshgrid(np.arange(nx) * dx, np.arange(ny) * dx, indexing="ij")
    hole = (X - 0.62) ** 2 + (Y - 0.33) ** 2 < 0.15 ** 2
    w = 0.012
    for name, M, W1, Lt, T in (("plain drain 0.1 wide", 0.1, 0.1, 0.0, 80.0), ("plain drain 0.5 wide", 0.5, 0.5, 0.0, 16.0),
                               ("funnel, mouth 0.5 into a channel 0.1, length 0.4", 0.5, 0.1, 0.4, 80.0), ("funnel, mouth 0.5 into a channel 0.1, length 0.1", 0.5, 0.1, 0.1, 80.0),
                               ("funnel, mouth 0.5 into a channel 0.25, length 0.4", 0.5, 0.25, 0.4, 40.0)):
        x1 = (nx0 - 1) * dx
        half = np.where(X <= x1 + Lt, M / 2 - (M / 2 - W1 / 2) * np.clip((X - x1) / max(Lt, 1e-9), 0, 1), W1 / 2)
        iend = nx0 + int(round((Lt + 0.05) / dx))
        inside = ((X < x1) & (X > 0) & (Y > 0) & (Y < (ny - 1) * dx) & ~hole) | ((X >= x1 - 1e-9) & (np.abs(Y - 0.5) < half) & (np.arange(nx)[:, None] <= iend))
        u, uo = np.zeros((nx, ny)), np.zeros((nx, ny))
        plate = (np.arange(nx)[:, None] < nx0) * np.ones((1, ny))
        ts, Es = [], []
        for k in range(int(T / dt)):
            t = k * dt
            un = 2 * u - uo
            un[1:-1, 1:-1] += dt * dt / dx ** 2 * (u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2] - 4 * u[1:-1, 1:-1])
            if k < 400:
                un[40, 100] += -(t - 5 * w) / w * np.exp(-(t - 5 * w) ** 2 / (2 * w * w))
            un[~inside] = 0.0
            un[iend, :] = np.where(inside[iend, :], u[iend - 1, :] + mur * (un[iend - 1, :] - u[iend, :]), 0.0)
            if k % 40 == 0 and k > 400:
                ts.append(t); Es.append(energy(un, u, plate))
            uo, u = u, un
        ts, Es = np.array(ts), np.array(Es)
        m = (ts > 1.0) & (Es > 1e-6 * Es[0])
        print(f"    {name:52s} {-1 / np.polyfit(ts[m], np.log(Es[m]), 1)[0]:6.2f}", flush=True)


def plate_memory_demo(pitch=20, jitter=0.0, quiet=False, stream=None, limit=None, cables=4, drop=None, kappa=0.02, exact=False, one_sign=False, seed=107, share=0.875, read=0.8):
    """H104: the whole chain at once, with real waves. A square plate, 1.5 on a side, with matched edges
    (H101) and four cables, one at the middle of each side. The plate's material stores charge where
    the field squared exceeds a threshold between three pulses and four (H95), and a spot that holds
    charge answers, when the field at it exceeds a lower threshold, by sending out a little wave of
    its own (H94). Sixteen cells in a 4 x 4 square, 0.1 apart (the wavelength is 0.075). Write: for
    each cell that is to hold a 1, the four cables each send one pulse, timed and sized so that the
    four arrive together and equal at that cell. Read: for each of the sixteen cells in turn the same
    four pulses are sent at 0.8 of the strength (four of them stay below the writing threshold, three
    of them below the answering one), and the cables listen for an answer. Predictions: charge is
    left at the cells written and nowhere else; all sixteen bits are read back right; the reading
    writes nothing. Nothing here is put in by formula: the pulses' sizes and arrival times come from
    one trial run with a single cable, and everything else is the wave equation on the grid.
    (A first run gave the whole plate the storing material. Next to each cable its own pulse is far
    above the threshold, so charge was left all round the cables (1295 units against 0.06 in a cell),
    and in the reading those places answered and fed themselves until the numbers overflowed. As H95
    said, the zone by the cables is lost: the storing material is now only in the middle, a square
    0.6 on a side.)"""
    say = (lambda *a_, **k_: None) if quiet else print
    dx = 0.005
    dt = 0.5 * dx
    n = 300
    mur = (dt - dx) / (dt + dx)
    w = 0.012
    src = [(10, 150), (289, 150), (150, 10), (150, 289)]
    sfn = lambda t: -(t - 5 * w) / w * np.exp(-(t - 5 * w) ** 2 / (2 * w * w))
    if one_sign:                                                     # H111: a push one way only; the wave it makes is positive everywhere, with a long wake
        sfn = lambda t: np.exp(-(t - 5 * w) ** 2 / (2 * w * w))
    X, Y = np.meshgrid(np.arange(n) * dx, np.arange(n) * dx, indexing="ij")
    region = (np.abs(X - 0.75) < 0.3) & (np.abs(Y - 0.75) < 0.3)   # where the plate's material stores and answers
    def run(fire, T, thr2=None, q=None, emit=None, thr_r=None, kappa=0.0, listen=False, line=False, grid=False):
        """fire: list of (cable, time, size). Returns what was asked for."""
        u, uo = np.zeros((n, n)), np.zeros((n, n))
        rec = np.zeros((int(T / dt), len(src))) if listen else None
        pk, tp = (np.zeros(n), np.zeros(n)) if line else (None, None)
        if grid:
            pk, tp = np.zeros((n, n)), np.zeros((n, n))
        top = 0.0
        for k in range(int(T / dt)):
            t = k * dt
            un = 2 * u - uo
            un[1:-1, 1:-1] += dt * dt / dx ** 2 * (u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2] - 4 * u[1:-1, 1:-1])
            for (j, t0, a) in fire:
                if 0 <= t - t0 < 10 * w:
                    un[src[j]] += a * sfn(t - t0)
            if emit is not None:
                v = u[emit]
                un[emit] += kappa * np.maximum(np.abs(v) - thr_r, 0.0) * np.sign(v)
            un[0, :] = u[1, :] + mur * (un[1, :] - u[0, :]); un[-1, :] = u[-2, :] + mur * (un[-2, :] - u[-1, :])
            un[:, 0] = u[:, 1] + mur * (un[:, 1] - u[:, 0]); un[:, -1] = u[:, -2] + mur * (un[:, -2] - u[:, -1])
            uo, u = u, un
            if q is not None:
                q += dt * np.maximum(u * u - thr2, 0.0) * region
            if listen:
                rec[k] = [u[s_] for s_ in src]
            if line:
                row = u[:, 150]
                better = row > pk
                pk[better] = row[better]; tp[better] = t + dt
            if grid:
                better = u > pk
                pk[better] = u[better]; tp[better] = t + dt
        return rec, pk, tp
    # one trial run with one cable: how large the pulse's top is at each distance, and when it comes
    _, pk, tp = run([(0, 0.0, 1.0)], 1.6, line=True)
    dist = (np.arange(n) - 10) * dx
    ok = (dist > 0.05) & (dist < 1.38)
    P = lambda d: np.interp(d, dist[ok], pk[ok])
    TP = lambda d: np.interp(d, dist[ok], tp[ok])
    say(f"trial run: the pulse's top at the distances 0.2, 0.4, 0.8: {P(0.2):.4f}, {P(0.4):.4f}, {P(0.8):.4f} (times sqrt(distance): {P(0.2) * np.sqrt(0.2):.4f}, {P(0.4) * np.sqrt(0.4):.4f}, {P(0.8) * np.sqrt(0.8):.4f})")
    if exact:
        # H110: on this grid a pulse two and a half steps wide keeps more of its height along the diagonals than along the axes
        # (up to 29 % at 45 degrees), so the size and time are taken for each cable and cell from a trial run on the whole grid
        _, pk2, tp2 = run([(0, 0.0, 1.0)], 1.6, grid=True)
    def seen(c, s_):                                                 # the cell's place as seen from the trial cable at (10, 150)
        if s_[0] == 10:
            return (c[0], 150 + abs(c[1] - s_[1]))
        if s_[0] == 289:
            return (299 - c[0], 150 + abs(c[1] - s_[1]))
        if s_[1] == 10:
            return (c[1], 150 + abs(c[0] - s_[0]))
        return (299 - c[1], 150 + abs(c[0] - s_[0]))
    if cables != 4:                                                  # H110: cables / 4 on each side, evenly spaced
        pos = [int(round((i_ + 0.5) / (cables // 4) * 300)) for i_ in range(cables // 4)]
        src = [(10, p_) for p_ in pos] + [(289, p_) for p_ in pos] + [(p_, 10) for p_ in pos] + [(p_, 289) for p_ in pos]
    thr_w = share * cables                                           # 3.5 for four cables
    thr_a = 2.6 if (cables == 4 and read == 0.8) else read * (cables - 0.75)
    cells = [(150 - (3 * pitch) // 2 + pitch * a, 150 - (3 * pitch) // 2 + pitch * b) for a in range(4) for b in range(4)]
    rng = np.random.default_rng(seed)
    jr = np.random.default_rng(109)
    bits = rng.integers(0, 2, 16)
    if limit is not None:                                            # H109: keep only the first few ones
        bits[np.where(bits == 1)[0][limit:]] = 0
    def aim(c, strength):
        if exact:
            pp = [pk2[seen(c, s_)] for s_ in src]
            tt = [tp2[seen(c, s_)] for s_ in src]
            return [(j, max(tt) + 0.02 - tt[j] + jitter * w * jr.normal(), strength / pp[j]) for j in range(len(src))]
        d = [np.hypot((c[0] - s_[0]) * dx, (c[1] - s_[1]) * dx) for s_ in src]
        tarr = max(TP(x_) for x_ in d) + 0.02
        return [(j, tarr - TP(d[j]) + jitter * w * jr.normal(), strength / P(d[j])) for j in range(len(src))]
    q = np.zeros((n, n))
    if stream is None:
        for c, b in zip(cells, bits):
            if b:
                run(aim(c, 1.0), 2.4, thr2=thr_w ** 2, q=q)
    else:                                                            # H109: all the writes in one run, the quartets following each other
        fire, k_ = [], 0
        for c, b in zip(cells, bits):
            if b:
                fire += [(j_, t0 + k_ * stream, a_) for (j_, t0, a_) in aim(c, 1.0) if j_ != drop]
                k_ += 1
        run(fire, 2.4 + k_ * stream, thr2=thr_w ** 2, q=q)
    box = min(0.03, (pitch // 2) * dx - dx / 2)
    near = lambda c: (np.abs(X - c[0] * dx) < box) & (np.abs(Y - c[1] * dx) < box)
    say("written (1 = a pulse quartet was aimed at the cell) and the charge found within 0.03 of each cell:")
    for a in range(4):
        say("    " + "   ".join(f"{bits[4 * a + b]} {q[near(cells[4 * a + b])].sum() * dx * dx * 1e4:7.3f}" for b in range(4)))
    allc = np.zeros((n, n), bool)
    for c in cells:
        allc |= near(c)
    say(f"    charge in the storing square outside the sixteen cells: {q[~allc].sum() * dx * dx * 1e4:.3f}; cells with charge: {sum(q[near(c)].sum() > 0 for c in cells)}, cells meant to have it: {bits.sum()}")
    spot = [np.sqrt((q[near(c)] > 0).sum()) * dx for c, b in zip(cells, bits) if b and q[near(c)].sum() > 0]
    say(f"    width of a written spot: {np.mean(spot) if spot else float('nan'):.3f} (wavelength 0.075)")
    emit = q > 0
    q2 = q.copy()
    sig = []
    for c in cells:
        fire = aim(c, read)                                          # the same pulses for the run with the stored charge and the run without
        base, _, _ = run(fire, 2.6, listen=True)
        ans, _, _ = run(fire, 2.6, thr2=thr_w ** 2, q=q2, emit=emit, thr_r=thr_a, kappa=kappa, listen=True)
        sig.append(np.sum((ans - base) ** 2))
    sig = np.array(sig)
    ref = sig.max() if sig.max() > 0 else 1.0
    say("read: the answer heard at the cables when each cell is aimed at (largest = 1), and the bit read:")
    got = (sig > 0.25 * ref).astype(int)
    for a in range(4):
        say("    " + "   ".join(f"{sig[4 * a + b] / ref:6.3f} -> {got[4 * a + b]}" for b in range(4)))
    say(f"bits read right: {int(np.sum(got == bits))} of 16; charge added by the sixteen readings: {(q2 - q).sum() * dx * dx * 1e4:.4f}")
    wrt = np.zeros((n, n), bool)
    for c, b in zip(cells, bits):
        if b:
            wrt |= near(c)
    say(f"    of the charge added by the readings: at the written cells {(q2 - q)[wrt].sum() * dx * dx * 1e4:.4f}, at the empty cells {(q2 - q)[allc & ~wrt].sum() * dx * dx * 1e4:.4f}, outside the cells {(q2 - q)[~allc].sum() * dx * dx * 1e4:.4f}")
    plate_memory_demo.added = (q2 - q).sum() * dx * dx * 1e4
    plate_memory_demo.span = tuple(f_([q[near(c)].sum() for c, b in zip(cells, bits) if b]) * dx * dx * 1e4 for f_ in (min, max))
    plate_memory_demo.cell = float(np.mean([q[near(c)].sum() for c, b in zip(cells, bits) if b])) * dx * dx * 1e4
    any_answer = (sig > 1e-4 * ref).astype(int)
    weakest = min([sig[k_] / ref for k_ in range(16) if bits[k_]] + [1.0])
    return (int(sum((q[near(c)].sum() > 0) == bool(b) for c, b in zip(cells, bits))), int(np.sum(got == bits)), q[~allc].sum() * dx * dx * 1e4,
            int(np.sum(any_answer == bits)), weakest)


def plate_memory_limits():
    """H105: how far the plate of H104 can be pushed. The same simulation with the sixteen cells closer
    together, and with errors in the timing of every pulse (writing and reading alike). Predictions,
    written before the run: the written spot is 0.017 across and the field round a target stays above
    the answering threshold out to a little more than that, so the cells can stand 0.05 and 0.03
    apart and errors begin at about 0.02 (a quarter of a wavelength); timing errors of 0.2 pulse
    widths do no harm and errors begin between 0.3 and 0.5 (H95 (e))."""
    print("distance between cells (wavelength 0.075)   cells with the right charge   bits read right (answer above a quarter of the largest)   (any answer at all)   weakest answer from a written cell   charge outside the cells")
    for pitch in (20, 10, 6, 4, 3, 2):
        wr, rd, out, rd2, wk = plate_memory_demo(pitch=pitch, quiet=True)
        print(f"    {pitch * 0.005:.3f} ({pitch * 0.005 / 0.075:.2f} wavelengths)                 {wr:2d} of 16                    {rd:2d} of 16                                           {rd2:2d} of 16            {wk:.4f}                               {out:.3f}", flush=True)
    print("timing error of each pulse (pulse widths), cells 0.1 apart   cells with the right charge   bits read right (a quarter of the largest)   (any answer at all)   weakest answer from a written cell")
    for jit in (0.05, 0.1, 0.2, 0.3, 0.5):
        wr, rd, out, rd2, wk = plate_memory_demo(jitter=jit, quiet=True)
        print(f"    {jit:.2f}                                                       {wr:2d} of 16                    {rd:2d} of 16                              {rd2:2d} of 16            {wk:.5f}", flush=True)


def two_state_element():
    """H106: what the storing material has to be, tried with an actual two-state element. H91 to H105
    assumed a rule: charge is stored where the field squared passes a threshold, and stays. Here each
    point of the material is instead a thing with two resting places, s = -1 and s = +1, and a hump
    between them (energy (s^2 - 1)^2 / 4), with friction, pushed by the field at that point. The field
    is the pulse that arrives at a target: a top with a dip half its size on either side (as much
    below as above). Three kinds of push: in proportion to the field with heavy friction; in
    proportion with light friction; and in proportion to the field squared, heavy friction.
    Predictions, written before the run: with heavy friction and a push in proportion there is a
    sharp least size A* that carries the element over, and it stays over when the pulse has gone; but
    above about twice A* the dips on either side are themselves large enough to carry it back, so the
    usable range is A* to about 2 A* (enough: three pulses are 0.75 of four); the same pulse upside
    down carries it back again, so such a memory can be rewritten; with light friction the element
    rattles over the hump and ends on either side in alternating bands: unreliable; with a push by the
    field squared there is one threshold and no way back (written once)."""
    dt = 0.002
    A = np.linspace(0.0, 12.0, 601)
    def final(kind, wdur, sign=1.0, start=-1.0):
        s = np.full(len(A), start); v = np.zeros(len(A))
        fr = 0.3 if kind == "light" else 1.0
        t0 = 4 * wdur + 1.0
        for k in range(int((t0 + 4 * wdur + 40.0) / dt)):
            t = k * dt - t0
            g = (1 - t * t / (wdur * wdur)) * np.exp(-t * t / (2 * wdur * wdur))
            push = sign * A * g if kind != "squared" else (A * g) ** 2
            f = s - s ** 3 + push
            if kind == "light":
                v += dt * (f - fr * v); s += dt * v
            else:
                s += dt * f / fr
        return s > 0
    print("push                         pulse length x the element's own rate   least size that carries it over A*   first size above A* that fails / A*   upside-down pulse of 1.2 A* carries it back")
    out = {}
    for kind, name in (("heavy", "in proportion, heavy friction"), ("light", "in proportion, light friction"), ("squared", "field squared, heavy friction")):
        for wdur in (0.3, 1.0, 3.0):
            fl = final(kind, wdur)
            if not fl.any():
                print(f"{name:28s} {wdur * np.sqrt(2):5.2f}                                   never (up to 12)")
                continue
            i0 = np.argmax(fl)
            fails = np.where(~fl[i0:])[0]
            hi = A[i0 + fails[0]] / A[i0] if len(fails) else float("inf")
            back = final(kind, wdur, sign=-1.0, start=1.0)
            i12 = np.argmin(np.abs(A - 1.2 * A[i0]))
            out[(kind, wdur)] = (A[i0], hi)
            print(f"{name:28s} {wdur * np.sqrt(2):5.2f}                                   {A[i0]:.2f}                                 {hi if np.isfinite(hi) else float('inf'):.2f}                                  {'yes' if not back[i12] else 'no'}", flush=True)
    print("static push that removes the hump: 2 / (3 sqrt(3)) = 0.385 (slow pulses should need that); the dips of the pulse are 2 exp(-3/2) = 0.446 of its top")


def stretched_pulses():
    """H107: pulses that spread, sent stretched so that they are short only at the target. H95 took a
    pulse to keep its shape; over the 60 000 pulse lengths a billion cells would need, no real plate
    does (H87): the frequencies travel at slightly different speeds and the pulse spreads. But the
    spreading can be undone in advance: send the pulse already stretched the other way, and it is
    shortest exactly at the target's distance. Predictions, written before the run: (a) a pulse of
    width w spreads to w sqrt(1 + (x / L)^2), L = w^2 / b for a line whose wave number has the term
    b (f - f0)^2 / 2; sent stretched for the distance X it is back to w at X and wider on both sides
    of it; (b) on the plate of H95 this turns a fault into a help: near its own cable a pre-stretched
    pulse is long and low, so the zone by the cables is no longer written, and THREE cables, which
    failed in H95 because a far cable had to send too strongly, now write most cells alone; the
    shorter L is (the more the plate spreads the pulses), the better.
    In (b) the pulses are taken as humps that add (their inner swinging is left out)."""
    # (a) one line, by the frequencies
    nt = 1 << 14
    T = 400.0
    t = (np.arange(nt) - nt // 2) * (T / nt)
    Om = 2 * np.pi * np.fft.fftfreq(nt, T / nt)
    w, b = 1.0, 0.5
    L = w * w / b
    width = lambda a: np.sqrt(np.sum(t * t * np.abs(a) ** 2) / np.sum(np.abs(a) ** 2) - (np.sum(t * np.abs(a) ** 2) / np.sum(np.abs(a) ** 2)) ** 2) * np.sqrt(2)
    a0 = np.exp(-t * t / (2 * w * w))
    go = lambda a, x: np.fft.ifft(np.fft.fft(a) * np.exp(0.5j * b * x * Om ** 2))
    print(f"(a) a pulse of width {w} on a line that spreads it (L = w^2 / b = {L}):")
    print("    distance / L   width, sent plain   w sqrt(1 + (x / L)^2)   width, sent stretched for the distance 5 L   top, sent stretched (1 = plain at the start)")
    pre = go(a0, -5 * L)
    for xl in (0.0, 1.0, 2.5, 4.0, 5.0, 6.0, 10.0):
        p1, p2 = go(a0, xl * L), go(pre, xl * L)
        print(f"    {xl:5.1f}          {width(p1):7.3f}             {w * np.sqrt(1 + xl ** 2):7.3f}                 {width(p2):7.3f}                                      {np.abs(p2).max():.3f}")
    # (b) the plate of H95
    lam = 1.0
    R = 60.0 / (2 * np.pi)
    gx = np.arange(-R, R + 1e-9, 0.1)
    X, Y = np.meshgrid(gx, gx, indexing="ij")
    rr = np.sqrt(X ** 2 + Y ** 2)
    pin = np.stack([X[rr < 0.8 * R], Y[rr < 0.8 * R]], 1)
    prim = np.stack([X[(rr >= 0.8 * R) & (rr < 0.97 * R)], Y[(rr >= 0.8 * R) & (rr < 0.97 * R)]], 1)
    cx = np.arange(-R, R, 0.5)
    CX, CY = np.meshgrid(cx, cx, indexing="ij")
    cm = CX ** 2 + CY ** 2 < (0.8 * R) ** 2
    cells = np.stack([CX[cm], CY[cm]], 1)
    w = 0.2
    def peak(P, src, tgt, LD, full=False):
        d = np.linalg.norm(P[:, None, :] - src[None, :, :], axis=2)
        dt_ = np.linalg.norm(tgt[None, :] - src, axis=1)
        we = w * np.sqrt(1 + ((d - dt_[None, :]) / LD) ** 2) if np.isfinite(LD) else np.full_like(d, w)
        a = np.sqrt(dt_[None, :] / np.maximum(d, 0.05)) * np.sqrt(w / we)
        tau = d - dt_[None, :]
        N = src.shape[0]
        if full:
            cand = [np.full(len(P), t_) for t_ in np.arange(tau.min() - 1, tau.max() + 1, 0.05)]
        else:
            cand = [tau[:, j] for j in range(N)] + [np.zeros(len(P)), (a * tau / we).sum(1) / (a / we).sum(1)]
            for i in range(N):
                for j in range(i + 1, N):
                    cand.append((tau[:, i] + tau[:, j]) / 2)
                    cand.append((a[:, i] * tau[:, i] / we[:, i] + a[:, j] * tau[:, j] / we[:, j]) / (a[:, i] / we[:, i] + a[:, j] / we[:, j]))
        best = np.zeros(len(P))
        for t_ in cand:
            best = np.maximum(best, (a * np.exp(-(t_[:, None] - tau) ** 2 / (2 * we * we))).sum(1))
        return best
    print(f"(b) the plate of H95 (radius {R:.2f}, pulse width {w} at the target), threshold between N - 1 pulses and N:")
    print("    cables   L (the distance at which a pulse is sqrt(2) times as long)   cells written alone, of 737   targets for which the zone by the cables is also written")
    for N in (2, 3, 4):
        ang = np.pi / 2 + np.linspace(0, 2 * np.pi, N, endpoint=False)
        src = R * np.stack([np.cos(ang), np.sin(ang)], 1)
        for LD in (np.inf, 10.0, 3.0, 1.0, 0.3):
            ok, rim = 0, 0
            for c in range(len(cells)):
                wr = pin[peak(pin, src, cells[c], LD) > N - 0.5]
                ok += len(wr) > 0 and np.all(np.linalg.norm(wr - cells[c], axis=1) < 0.45)
                rim += np.any(peak(prim, src, cells[c], LD) > N - 0.5)
            print(f"    {N}        {'none (no spreading)' if not np.isfinite(LD) else f'{LD:4.1f}':20s}                                  {ok:4d}                          {rim:4d}", flush=True)
    src = R * np.stack([np.cos(np.pi / 2 + np.linspace(0, 2 * np.pi, 3, endpoint=False)), np.sin(np.pi / 2 + np.linspace(0, 2 * np.pi, 3, endpoint=False))], 1)
    worst = max(np.max(np.abs(peak(pin[::9], src, cells[c], 1.0, full=True) - peak(pin[::9], src, cells[c], 1.0))) for c in (0, 200, 400, 700))
    print(f"    the shortcut for the largest value in time against a full scan of times (3 cables, L = 1, 4 targets): largest difference {worst:.3f}")


def critical_field():
    """H108: the field that ends superconduction, from the gap alone, against eight metals. The gap of
    H73 changes how the electrons' states are filled, and so their entropy; below T_c the superconductor
    has less entropy than the normal metal would have, and the free energy it has gained by T = 0 is the
    sum of that difference from 0 to T_c. A magnetic field kept out costs B^2 / (2 mu_0), so
    superconduction ends at B_c^2 / (2 mu_0) = that gain. The normal metal's entropy is gamma T (gamma
    measured from the heat capacity), so the model gives a pure number,
    C = B_c^2 / (mu_0 gamma T_c^2), with nothing to fit. Predictions: C = (3 / (2 pi^2)) (gap / k T_c)^2
    = 0.473 (the gain as half the density of states times the gap squared is from memory; the entropy
    sum below does not use it); metals with weak attraction lie within some 10-15 % of that; lead and
    mercury, known for strong attraction, lie well above.
    Measured: T_c and critical field from the table on the HyperPhysics page (from Kittel), gamma from
    the table in Wikipedia's article on the electronic specific heat, both fetched; atomic weights and
    densities (to turn gamma per mole into gamma per volume) from memory."""
    from scipy import constants as C
    from scipy.integrate import quad
    from scipy.optimize import brentq
    lam = 0.2
    def rhs(D, T):
        f = lambda x: np.tanh(np.sqrt(x * x + D * D) / (2 * T)) / np.sqrt(x * x + D * D) if T > 0 else 1 / np.sqrt(x * x + D * D)
        pts = sorted(p for p in (D, 2 * T, 10 * T, 10 * D) if 0 < p < 1.0)
        return quad(f, 0, 1.0, points=pts or None, limit=400)[0]
    D0 = brentq(lambda D: rhs(D, 0.0) - 1 / lam, 1e-12, 1.0)
    Tc = brentq(lambda T: rhs(1e-12, T) - 1 / lam, 1e-9, 1.0)
    h = lambda E: np.log1p(np.exp(-E)) + E * np.exp(-E) / (1 + np.exp(-E))   # entropy of one state at the energy E (in units of k T)
    print(f"entropy of the normal metal: integral of h = {quad(h, 0, 60)[0]:.6f}; pi^2 / 6 = {np.pi ** 2 / 6:.6f}")
    tn, tw = np.polynomial.legendre.leggauss(40)
    tn, tw = (tn + 1) / 2, tw / 2
    gain = 0.0
    for t, wt in zip(tn, tw):
        T = t * Tc
        D = brentq(lambda D_: rhs(D_, T) - 1 / lam, 1e-14, 2 * D0) if rhs(1e-14, T) > 1 / lam else 0.0
        ss = 6 / np.pi ** 2 * t * quad(lambda x: h(np.sqrt(x * x + (D / T) ** 2)), 0, 60)[0]
        gain += wt * (t - ss)
    Cm = 2 * gain
    print(f"gap / k T_c = {D0 / Tc:.4f}; C from the entropy = {Cm:.4f}; (3 / (2 pi^2)) (gap / k T_c)^2 = {3 / (2 * np.pi ** 2) * (D0 / Tc) ** 2:.4f}")
    data = (("Al", 1.140, 105, 1.35, 26.98, 2.70), ("Zn", 0.875, 53, 0.64, 65.38, 7.14), ("Ga", 1.091, 51, 0.596, 69.72, 5.91), ("Cd", 0.56, 30, 0.688, 112.41, 8.65),
            ("In", 3.4035, 293, 1.69, 114.82, 7.31), ("Sn", 3.722, 309, 1.78, 118.71, 7.29), ("Hg", 4.153, 412, 1.79, 200.59, 14.2), ("Pb", 7.193, 803, 2.98, 207.2, 11.34))
    print("metal   T_c (K)   B_c (gauss)   gamma (mJ / mol K^2)   C measured   over the model's   2 gap / k T_c that this C would mean (model: 3.528)")
    for name, tc, bc, gm, aw, rho in data:
        gv = gm * 1e-3 / (aw / rho * 1e-6)
        cm = (bc * 1e-4) ** 2 / (C.mu_0 * gv * tc * tc)
        print(f"{name:5s}   {tc:6.3f}    {bc:5.0f}         {gm:5.3f}                  {cm:.3f}        {cm / Cm:.2f}                {2 * np.sqrt(cm * 2 * np.pi ** 2 / 3):.2f}")
    # added after the run: gallium lay 27 % below. A second table (Wikipedia's list of superconductors, fetched) gives other values for two of the metals
    print("second source for T_c and B_c (Wikipedia, List of superconductors; the other metals have one digit there):")
    for name, tc, bc, gm, aw, rho in (("Ga", 1.083, 58, 0.596, 69.72, 5.91), ("Cd", 0.52, 28, 0.688, 112.41, 8.65)):
        gv = gm * 1e-3 / (aw / rho * 1e-6)
        cm = (bc * 1e-4) ** 2 / (C.mu_0 * gv * tc * tc)
        print(f"{name:5s}   {tc:6.3f}    {bc:5.0f}         {gm:5.3f}                  {cm:.3f}        {cm / Cm:.2f}")


def writes_in_a_stream():
    """H109: must the plate be quiet between two writes? In H104 every write started from a quiet
    plate, so the rate of writing was one cell for each crossing time. Here the seven quartets of
    pulses follow each other at the spacing dt, all in the plate at once. Predictions, written before
    the run: four pulses from different quartets do not meet anywhere (three pulses of one quartet
    meet only at that quartet's own target, and a pulse of another quartet passes there at another
    time), so the writes do not disturb each other as long as the quartets are a few pulse lengths
    apart: the same seven cells and no others are charged for dt = 1.0 down to about 0.05, and it
    fails when dt is about the pulse's own length (0.02 to 0.03). The rate of writing is then set by
    the pulse's length, not by the plate's size.
    (Refuted: see the result. The argument overlooked that two pulses of one quartet and two of
    another can meet, and that at a spacing equal to the cells' own spacing two quartets' pulses
    from one cable are sent at the same moment and travel as one pulse of double size.)"""
    print("spacing between the quartets (the plate's crossing time is 1.5; the pulse lasts about 0.03)   cells with the right charge   charge outside the cells   bits read right afterwards")
    for dt_ in (1.0, 0.37, 0.3, 0.13, 0.1, 0.071, 0.05, 0.03, 0.02):
        wr, rd, out, rd2, wk = plate_memory_demo(quiet=True, stream=dt_)
        print(f"    {dt_:5.2f}                                                                                      {wr:2d} of 16                    {out:.3f}                      {rd:2d} of 16", flush=True)
    # added after the run: is it the number of quartets in the plate at once that does it?
    print("quartets in the stream, 0.1 apart   cells with the right charge   charge outside the cells   mixed ways of taking one pulse from each cable (n^4 - n)")
    for k_ in (2, 3, 4, 5):
        wr, rd, out, rd2, wk = plate_memory_demo(quiet=True, stream=0.1, limit=k_)
        print(f"    {k_}                                 {wr:2d} of 16                    {out:8.3f}                   {k_ ** 4 - k_}", flush=True)


def _pulse_height_by_direction():
    """The grid's own fault in H104 to H110: the height of one cable's pulse at the same distance in different directions."""
    dx = 0.005; dt = 0.5 * dx; n = 300; mur = (dt - dx) / (dt + dx); w = 0.012
    sfn = lambda t: -(t - 5 * w) / w * np.exp(-(t - 5 * w) ** 2 / (2 * w * w))
    u, uo = np.zeros((n, n)), np.zeros((n, n))
    pts = {}
    for d in (0.4, 0.7, 1.0):
        for ang in (0, 10, 20, 30, 45):
            x = 10 + d / dx * np.cos(np.radians(ang)); y = 150 + d / dx * np.sin(np.radians(ang))
            if 2 < x < n - 3 and 2 < y < n - 3:
                pts[(d, ang)] = (int(round(x)), int(round(y)))
    pk = {k: 0.0 for k in pts}
    for k in range(int(1.6 / dt)):
        t = k * dt
        un = 2 * u - uo
        un[1:-1, 1:-1] += dt * dt / dx ** 2 * (u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2] - 4 * u[1:-1, 1:-1])
        if 0 <= t < 10 * w:
            un[10, 150] += sfn(t)
        un[0, :] = u[1, :] + mur * (un[1, :] - u[0, :]); un[-1, :] = u[-2, :] + mur * (un[-2, :] - u[-1, :])
        un[:, 0] = u[:, 1] + mur * (un[:, 1] - u[:, 0]); un[:, -1] = u[:, -2] + mur * (un[:, -2] - u[:, -1])
        uo, u = u, un
        for kk, p in pts.items():
            pk[kk] = max(pk[kk], u[p])
    print("distance   angle from the grid's axis (degrees)   pulse's top   over the top along the axis")
    for (d, ang), v in pk.items():
        print(f"  {d:.1f}        {ang:2d}                                     {v:.4f}        {v / pk[(d, 0)]:.3f}")


def stream_with_more_cables():
    """H110: what spoiled the stream of H109, and whether more cables mend it. Any three pulses from
    three different cables meet at one point at one moment (three conditions, and place and time are
    three unknowns); within one quartet that point is the target, but three pulses taken from
    different quartets meet somewhere else, and there their sizes are not 1 each: a pulse is larger
    nearer its own cable. Three pulses of mean size 7/6 pass the threshold 3.5 without any fourth.
    Predictions, written before the run. (a) With one of the four cables silent no quartet can write
    its own cell, but strays of three strong pulses remain: more than a third of the stray charge of
    H109 is still there at the spacings 0.3 and 0.13. (b) With N cables and the threshold at the same
    share, 0.875 N, a stray needs N - 1 pulses of ordinary size together, or fewer but stronger; all
    but three of them must be there by chance. So at the spacings 0.37 and 0.13: eight cables leave at
    least ten times less stray charge than four and all 16 cells right; twelve cables leave none.
    At 0.05 every number of cables does worse than at 0.37."""
    print("(a) four cables, the stream of H109 with one cable silent")
    print("spacing   charge outside the cells, all four cables   with cable 0 silent")
    for dt_ in (0.3, 0.13):
        full = plate_memory_demo(quiet=True, stream=dt_)[2]
        three = plate_memory_demo(quiet=True, stream=dt_, drop=0)[2]
        print(f"    {dt_:.2f}    {full:8.3f}                                    {three:8.3f}", flush=True)
    _pulse_height_by_direction()
    # (b) was first run with every pulse's size taken from its distance alone, as in H104. With cables off the grid's axes that
    # is wrong by up to 20 % (see plate_memory_demo, exact), and the readings then left charge. Run again with the sizes right.
    print("(b) cables   spacing between the writes (none = a quiet plate for each)   cells with the right charge   charge outside the cells   the same in written cells' charges   bits read right afterwards   charge added by the readings")
    for nc in (4, 8, 12):
        cell = None
        for dt_ in (None, 0.37, 0.13, 0.05):
            wr, rd, out, rd2, wk = plate_memory_demo(quiet=True, stream=dt_, cables=nc, exact=True)
            if dt_ is None:
                cell = plate_memory_demo.cell
            print(f"    {nc:2d}       {'none' if dt_ is None else format(dt_, '.2f')}                                                              {wr:2d} of 16                    {out:8.3f}                   {out / cell:8.2f}                             {rd:2d} of 16                     {plate_memory_demo.added:.4f}", flush=True)
    # what a quiet plate between the writes costs (H109: clean at one write for each 2/3 of the crossing time); speeds from memory
    for name, side, speed in (("glass plate, 10 cm, light at c / 1.5", 0.10, 299792458.0 / 1.5), ("aluminium block, 20 cm, sound at 6300 m/s", 0.20, 6300.0)):
        per = 2.0 / 3.0 * side / speed
        print(f"{name}: one write each {per:.3g} s, {1 / per:.3g} writes a second, a billion cells in {1e9 * per:.3g} s")


def _wake_behind_pulse():
    """H111: what one cable's pulse leaves behind it at a fixed place, for a push and pull and for a push only."""
    dx = 0.005; dt = 0.5 * dx; n = 300; mur = (dt - dx) / (dt + dx); w = 0.012
    for name, sfn in (("push and pull", lambda t: -(t - 5 * w) / w * np.exp(-(t - 5 * w) ** 2 / (2 * w * w))), ("push only", lambda t: np.exp(-(t - 5 * w) ** 2 / (2 * w * w)))):
        u, uo = np.zeros((n, n)), np.zeros((n, n))
        rec = []
        for k in range(int(2.2 / dt)):
            t = k * dt
            un = 2 * u - uo
            un[1:-1, 1:-1] += dt * dt / dx ** 2 * (u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2] - 4 * u[1:-1, 1:-1])
            if 0 <= t < 10 * w:
                un[10, 150] += sfn(t)
            un[0, :] = u[1, :] + mur * (un[1, :] - u[0, :]); un[-1, :] = u[-2, :] + mur * (un[-2, :] - u[-1, :])
            un[:, 0] = u[:, 1] + mur * (un[:, 1] - u[:, 0]); un[:, -1] = u[:, -2] + mur * (un[:, -2] - u[:, -1])
            uo, u = u, un
            rec.append(u[150, 150])
        rec = np.array(rec); kp = int(np.argmax(rec)); top = rec[kp]
        print(name + ": the field at the distance 0.7, as a share of the pulse's top, at the times after the top " + ", ".join(f"{tau}: {rec[kp + int(tau / dt)] / top:+.3f}" for tau in (0.05, 0.13, 0.37, 0.74, 1.1)) + f";   sqrt(w / time) at 0.37: {np.sqrt(w / 0.37):.3f}")


def one_signed_pulses():
    """H111: pulses that swing one way only. In H110 a written cell was left empty at the spacing 0.13
    because the other writes' pulses, passing through at its moment, took from its sum: a pulse made by
    a push and a pull swings both ways. A cable that only pushes makes a wave that is positive
    everywhere (in a plate, a hump with a long shallow wake behind it). Predictions, written before the
    run, for eight cables: (1) with one-signed pulses no written cell is left empty at 0.13, and every
    written cell holds at least the charge it gets on a quiet plate, since passers-by can only add;
    (2) the price is stray charge at 0.13, where the two-signed pulses left none: the wakes of all the
    pulses in the plate lift the field everywhere; (3) at 0.37 still none.
    (Result: (1) holds, emptily; (2) far worse than predicted and (3) refuted: the whole storing
    square is written at both spacings.)"""
    print("eight cables   spacing between the writes   cells with the right charge   least and greatest charge in a written cell (quiet plate = 1)   charge outside the cells, in cells' charges   bits read right")
    for sign, name in ((False, "push and pull"), (True, "push only")):
        cell = None
        for dt_ in (None, 0.37, 0.13):
            wr, rd, out, rd2, wk = plate_memory_demo(quiet=True, stream=dt_, cables=8, exact=True, one_sign=sign)
            if dt_ is None:
                cell = plate_memory_demo.cell
            lo, hi = plate_memory_demo.span
            print(f"    {name:14s} {'none' if dt_ is None else format(dt_, '.2f')}        {wr:2d} of 16        {lo / cell:.2f} to {hi / cell:.2f}        {out / cell:8.2f}        {rd:2d} of 16", flush=True)
    # added after the run: the wake itself
    _wake_behind_pulse()


def wake_in_a_block():
    """H112: in a solid block a one-signed pulse leaves no wake. H111 found that in a plate a pulse made
    by a push only leaves 17 % of its top behind it after 0.37, which ruins a stream of writes. In
    three dimensions the wave from a point that is pushed for a short while is that same push, delayed
    and weakened as 1 / distance, and nothing after it (a known property, from memory; here tested).
    The same grid method in a plate and in a block, with the same pulse (width 0.03, three grid steps),
    the field recorded 0.4 from the cable. Predictions, written before the run: in the plate the
    share of the top left after 0.05, 0.13 and 0.3 is near sqrt(w / time) = 0.77, 0.48, 0.32 (the
    rough estimate of H111); in the block it is under 0.02 at all three.
    (The time 0.05 was a careless choice: it is 1.7 pulse widths after the top, where the pulse
    itself still has a quarter of its height. The grid repeats itself, so the first echo is the
    pulse coming round, and the recording stops as it arrives.)"""
    dx, w = 0.01, 0.03
    dt = 0.5 * dx
    sfn = lambda t: np.exp(-(t - 5 * w) ** 2 / (2 * w * w))
    print("share of the pulse's top left at a place 0.4 from the cable, at the time after the top   0.05     0.13     0.30")
    for name, shape in (("plate (two dimensions)", (241, 241)), ("block (three dimensions)", (121, 121, 121))):
        u, uo = np.zeros(shape), np.zeros(shape)
        mid = tuple(s_ // 2 for s_ in shape)
        at = (mid[0] + 40,) + mid[1:]
        rec = []
        for k in range(int(0.92 / dt)):                              # the pulse coming round the grid reaches the place only after this
            t = k * dt
            lap = -2 * len(shape) * u
            for ax in range(len(shape)):
                lap += np.roll(u, 1, ax) + np.roll(u, -1, ax)
            un = 2 * u - uo + dt * dt / dx ** 2 * lap
            if t < 10 * w:
                un[mid] += sfn(t)
            uo, u = u, un
            rec.append(u[at])
        rec = np.array(rec)
        kp = int(np.argmax(rec))
        print(f"    {name:26s}                                                                 " + "   ".join(f"{rec[kp + int(tau / dt)] / rec[kp]:+.3f}" for tau in (0.05, 0.13, 0.30)), flush=True)
    print(f"    sqrt(w / time):                                                                           " + "   ".join(f"{np.sqrt(w / tau):+.3f}" for tau in (0.05, 0.13, 0.30)))


def stream_in_a_block(many=False, seed=113, edge=None, writes=12, spacings=None, only=None, share=0.875, jitter=0.0, echo=0.0):
    """H113: a stream of writes in the block. In three dimensions a pulse from a point is the push
    itself, delayed and weakened as 1 / distance, with no wake (H112), so the field of any number of
    pulses is a plain sum and no grid is needed. A cube of side 1 with eight senders at its corners,
    targets in the middle half, pulses of length 0.01, threshold at 7 of the 8 pulses (the share of
    H110). Twelve writes follow each other at the spacing dt (corner to corner takes 1.7). Counted:
    targets whose field passes the threshold at their own moment, and the share of 3000 random
    points of the middle half, away from the targets, where the field passes it at any time.
    Predictions, written before the run. On a quiet block: all twelve written and no strays, for
    both kinds of pulse. One-signed pulses: every target is written at every spacing (passers-by can
    only add); strays appear when several writes are in the block, since four spheres always meet in
    a point and a pulse is up to three times its size nearer its sender: under 0.1 % of the points
    at 0.37, between 0.1 % and 10 % at 0.13, more at 0.05 and 0.02. Two-signed pulses: fewer strays
    than one-signed at the same spacing, but targets lost at 0.05 and 0.02.
    H114 (many=True): the same with 26 senders (corners, middles of the edges and of the faces) and
    the threshold at the same share, 22.75. Predictions, written before the run: the passing pulses'
    sum grows as the number of senders and its swings only as the square root, so both failures
    shrink: one-signed pulses leave no strays at 0.13 (3 % with eight senders) and under 5 % at 0.05
    (45 %); two-signed pulses write all twelve targets at 0.13 with no strays, and lose fewer than
    with eight senders at 0.05 and 0.02.
    H115 (edge=5): the user's question, whether many more senders, as in an array of aerials, can
    take the place of a quiet block. 98 senders (the points of a 5 x 5 x 5 lattice that lie on the
    faces), threshold at the same share, a burst of twelve writes. Predictions, written before the
    run: one-signed pulses leave no strays at 0.05 (2 to 7 % with 26 senders) and a few per cent at
    most at 0.02 (30 to 38 %); two-signed pulses write all twelve at 0.13 and lose at most one at
    0.05.
    H116 (echo=r): the block's faces send a share r of every pulse back. To first order the echo of
    a sender in a face is the wave of the sender's mirror image in that face, r times as strong
    (a sender lying in a face has no separate echo from it: that is part of the sender). Echoes of
    echoes, r squared and beyond, are left out."""
    rng = np.random.default_rng(seed)
    S = np.array([[x_, y_, z_] for x_ in (0, 1) for y_ in (0, 1) for z_ in (0, 1)], float)
    w, nw, thr = 0.01, writes, 7.0
    if many:
        S = np.array([[x_, y_, z_] for x_ in (0, 0.5, 1) for y_ in (0, 0.5, 1) for z_ in (0, 0.5, 1) if (x_, y_, z_) != (0.5, 0.5, 0.5)], float)
        thr = 0.875 * len(S)
    if edge:
        g_ = np.linspace(0, 1, edge)
        S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
        thr = share * len(S)
    T = 0.25 + 0.5 * rng.random((nw, 3))
    pts = 0.25 + 0.5 * rng.random((100 if writes > 12 else 300 if edge else 1000 if many else 3000, 3))
    pts = pts[np.min(np.linalg.norm(pts[:, None, :] - T[None], axis=2), axis=1) > 5 * w]
    dT = np.linalg.norm(T[:, None, :] - S[None], axis=2)             # write, sender
    late = jitter * w * np.random.default_rng(seed + 1000).normal(size=dT.shape)   # each pulse sent a little early or late
    own_, fac_, Sx = list(range(len(S))), [1.0] * len(S), [tuple(p_) for p_ in S]
    if echo:
        for i_, p_ in enumerate(S):
            for ax in range(3):
                for face in (0.0, 1.0):
                    if p_[ax] != face:
                        q_ = list(p_)
                        q_[ax] = 2 * face - p_[ax]
                        Sx.append(tuple(q_)); own_.append(i_); fac_.append(echo)
    Sx, own_, fac_ = np.array(Sx, float), np.array(own_), np.array(fac_)
    shapes = (("push only", lambda x: np.exp(-x * x / 2)), ("push and pull", lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)))
    def top(P, tk, which, shape, own=None):
        """Largest field at each point of P over the candidate times, from the writes in `which` sent to arrive at the times tk."""
        dP = np.linalg.norm(P[:, None, :] - Sx[None], axis=2)        # point, sender or mirror image
        arr = (tk[which, None] - dT[which] + late[which])[:, own_][None] + dP[:, None, :]    # point, write, sender or image
        amp = (fac_[None] * dT[which][:, own_])[None] / dP[:, None, :]
        arr, amp = arr.reshape(len(P), -1), amp.reshape(len(P), -1)
        out = np.zeros(len(P))
        ch = 1 if writes > 12 else 6 if edge else 20 if many else 200
        stride = max(1, arr.shape[1] // 2000)                        # with very many pulses, every few arrival times only
        for i0 in range(0, len(P), ch):
            a_, m_ = arr[i0:i0 + ch], amp[i0:i0 + ch]
            cand = (a_[:, ::stride] if edge else np.concatenate([a_, a_ - w / 2, a_ + w / 2], axis=1)) if own is None else np.stack([own[i0:i0 + ch] + e_ for e_ in (-w / 2, 0.0, w / 2)], axis=1)
            step = max(1, int(8e6 // a_.shape[1]))                    # a piece of the candidate times at a time, to bound the memory
            f = np.concatenate([np.sum(m_[:, None, :] * shape((cand[:, c0:c0 + step, None] - a_[:, None, :]) / w), axis=2) for c0 in range(0, cand.shape[1], step)], axis=1)
            out[i0:i0 + ch] = f.max(axis=1)
        return out
    print(f"points tried away from the targets: {len(pts)}")
    print(f"pulse           spacing between the writes   targets written, of {nw}   share of the points written by mistake   largest field at such a point (threshold {thr:g}, a target {len(S)})")
    for name, shape in shapes:
        if only and name != only:
            continue
        for dt_ in (spacings or ((0.13, 0.05, 0.02, 0.01) if edge else (None, 0.37, 0.13, 0.05, 0.02))):
            if dt_ is None:
                tk = np.full(nw, 2.0)
                hit = np.array([top(T[k:k + 1], tk, [k], shape, own=tk[k:k + 1])[0] for k in range(nw)])
                stray = np.max([top(pts, tk, [k], shape) for k in range(nw)], axis=0)
            else:
                tk = 2.0 + dt_ * np.arange(nw)
                hit = top(T, tk, list(range(nw)), shape, own=tk)
                stray = top(pts, tk, list(range(nw)), shape)
            print(f"{name:14s}  {'quiet block' if dt_ is None else format(dt_, '.2f'):12s}                 {int(np.sum(hit >= thr)):2d}                       {np.mean(stray >= thr):.4f}                                   {stray.max():.2f}", flush=True)


def stream_with_many_senders():
    """H114: see stream_in_a_block."""
    stream_in_a_block(many=True)
    # added after the run: three other sets of twelve targets and of points
    for seed in (1, 2, 3):
        print(f"another set of targets and points (seed {seed}):")
        stream_in_a_block(many=True, seed=seed)
    for seed in (1, 2, 3):
        print(f"eight senders, another set of targets and points (seed {seed}):")
        stream_in_a_block(seed=seed)
    # added after H115: the threshold at 0.6 of the sum, two-signed pulses
    for seed in (113, 1, 2):
        for share in (0.875, 0.6):
            print(f"26 senders, set of targets (seed {seed}), the threshold at {share} of the sum:")
            stream_in_a_block(edge=3, spacings=(0.13, 0.05, 0.02), only="push and pull", share=share, seed=seed)


def senders_like_an_array():
    """H115: see stream_in_a_block."""
    for seed in (113, 1):
        print(f"set of targets and points (seed {seed}):")
        stream_in_a_block(edge=5, seed=seed)
    # added after the run: more writes in the block at once, two-signed pulses, one pulse length apart
    for nw_ in (40, 80):
        print(f"{nw_} writes at the spacing 0.01:")
        stream_in_a_block(edge=5, writes=nw_, spacings=(0.01,), only="push and pull")
        print(f"{nw_} writes at the spacing 0.01, the threshold at 0.6 of the sum:")
        stream_in_a_block(edge=5, writes=nw_, spacings=(0.01,), only="push and pull", share=0.6)
    for seed in (1, 2):
        for share in (0.875, 0.6):
            print(f"40 writes at the spacing 0.01, another set of targets (seed {seed}), the threshold at {share} of the sum:")
            stream_in_a_block(edge=5, writes=40, spacings=(0.01,), only="push and pull", share=share, seed=seed)
    # added afterwards: errors in timing
    for jit in (0.2, 0.5, 1.0):
        print(f"40 writes at the spacing 0.01, the threshold at 0.6 of the sum, every pulse early or late by {jit} pulse lengths (rms):")
        stream_in_a_block(edge=5, writes=40, spacings=(0.01,), only="push and pull", share=0.6, jitter=jit)
    for seed in (1, 2):
        for jit in (0.2, 0.5):
            print(f"the same with another set of targets (seed {seed}), early or late by {jit} pulse lengths:")
            stream_in_a_block(edge=5, writes=40, spacings=(0.01,), only="push and pull", share=0.6, jitter=jit, seed=seed)
    print("a lasting stream: 160 writes at the spacing 0.03, the threshold at 0.6 of the sum:")
    stream_in_a_block(edge=5, writes=160, spacings=(0.03,), only="push and pull", share=0.6)


def echoes_in_the_stream():
    """H116: the stream of H115 (98 senders, forty writes one pulse length apart, two-signed pulses,
    the threshold at 0.6 of the sum) with echoes from the block's faces, to first order.
    Predictions, written before the run: the echoes are more passers-by, four to five for each
    pulse, each r times as strong and from farther off. With r = 0.1 and 0.3 nothing changes (40 of
    40, or 39, and no strays); with r = 1, faces that send everything back, a few targets of the
    forty are lost and some points are written by mistake."""
    for r_ in (0.0, 0.1, 0.3, 1.0):
        print(f"faces sending back {r_} of a pulse:")
        stream_in_a_block(edge=5, writes=40, spacings=(0.01,), only="push and pull", share=0.6, echo=r_)
    # The forty writes are a burst 0.4 long, and most echoes reach a place after it has passed. The fair trial is a lasting
    # stream (160 writes at the spacing 0.03, 4.8 long). Predicted before the run: with r = 0.3 at most 2 of 160 targets lost
    # and no strays; with r = 1 between 2 and 10 lost and a few points written by mistake.
    for r_ in (0.3, 1.0):
        print(f"a lasting stream, 160 writes at the spacing 0.03, faces sending back {r_} of a pulse:")
        stream_in_a_block(edge=5, writes=160, spacings=(0.03,), only="push and pull", share=0.6, echo=r_)


def plate_threshold_share():
    """H117: the threshold's share in the plate. In the block a threshold at 0.6 of the sum in place
    of 0.875 kept passing pulses from emptying a write (H114, H115). The plate of H110 with 8 and 12
    cables, the stream at the spacing 0.13 where one written cell in seven was emptied, now with the
    writing threshold at 0.6 of the sum (reading at 0.5 of the strength, on a quiet plate).
    Predictions, written before the run: on a quiet plate every cell is right with either share; in
    the stream at 0.13 no written cell is emptied at the share 0.6, but stray charge appears outside
    the cells, more with 8 cables than with 12, because in a plate a pulse is larger nearer its
    cable and a threshold of 4.8 is within reach of three or four strong pulses."""
    print("cables   share   bit pattern   spacing   cells with the right charge   least and greatest charge in a written cell (quiet plate = 1)   charge outside the cells, in cells' charges   bits read right")
    for nc in (8, 12):
        for share in (0.875, 0.6):
            for seed in (107, 1, 2):
                cell = None
                for dt_ in (None, 0.13):
                    wr, rd, out, rd2, wk = plate_memory_demo(quiet=True, stream=dt_, cables=nc, exact=True, seed=seed, share=share, read=0.8 if share == 0.875 else 0.5)
                    if dt_ is None:
                        cell = plate_memory_demo.cell
                    lo, hi = plate_memory_demo.span
                    print(f"  {nc:2d}     {share:.3f}   {seed:3d}           {'quiet' if dt_ is None else format(dt_, '.2f')}     {wr:2d} of 16      {lo / cell:.2f} to {hi / cell:.2f}      {out / cell:8.2f}      {rd:2d} of 16", flush=True)


def reading_in_a_stream():
    """H118: reading in a stream, listening with the same array. The block of H115 (98 senders on the
    faces, two-signed pulses). Of n cells in the middle half a random half hold charge. The cells are
    read one pulse length apart (0.01): for each cell in turn all senders send a pulse of 0.4 of the
    writing strength, timed to meet at it (sum there 39.2; the writing threshold is 58.8). A cell
    that holds charge answers whenever the field at it is beyond the answering threshold 23.5 (0.6 of
    the reading sum), by sending out the part of the field that is beyond it. Every sender records
    what reaches it (1 / distance, delayed). The answer of cell k is looked for in the recordings as
    the senders would have heard it: sender j's recording at the time the reading met at k plus the
    travel time from k to j, times that distance, summed over the senders (the array listening the
    way it sends). A full answer is 98 x (39.2 - 23.5); the bit is read as 1 above half of that.
    Left out: the answering waves' own effect on other cells, and the storing material's inner time.
    Predictions, written before the run: with 12 cells read in a burst all are read right and the
    reading writes nothing (the field stays under 58.8 at every cell); with 40 cells at most two
    are misread and nothing is written; the answers of other cells, which reach the senders out of
    step, add to the sum as the square root of the number of senders and stay well under half a
    full answer."""
    g_ = np.linspace(0, 1, 5)
    S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
    N, w, rho = len(S), 0.01, 0.4
    thr_w, thr_a = 0.6 * N, 0.6 * rho * N
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    full = N * (rho * N - thr_a)
    print(f"senders {N}; reading sum at a cell {rho * N:.1f}; answering threshold {thr_a:.1f}; writing threshold {thr_w:.1f}; a full answer {full:.0f}")
    print("cells read in the stream   set   bits read right   least answer from a cell with charge   greatest from one without (full answer = 1)   greatest field at any cell (writing threshold 58.8)   cells answering at a wrong moment")
    for n in (12, 40, 80):
        for seed in (118, 1, 2):
            rng = np.random.default_rng(seed)
            T = 0.25 + 0.5 * rng.random((n, 3))
            bit = rng.permutation(n) < n // 2
            d = np.linalg.norm(T[:, None, :] - S[None], axis=2)      # cell, sender
            tk = 2.0 + 0.01 * np.arange(n)
            launch = tk[:, None] - d                                 # the pulse for cell k leaves sender j then
            tt = np.arange(0.5, tk[-1] + 2.0, w / 5)
            # the field at each cell through the whole stream
            u = np.zeros((n, len(tt)))
            for c in range(n):
                arr = (launch + d[c][None]).ravel()                  # every pulse's arrival at the cell c
                amp = (rho * d / d[c][None]).ravel()
                for i0 in range(0, len(tt), 400):
                    u[c, i0:i0 + 400] = np.sum(amp[None] * shape((tt[i0:i0 + 400, None] - arr[None]) / w), axis=1)
            emit = np.where(bit[:, None], np.sign(u) * np.maximum(np.abs(u) - thr_a, 0.0), 0.0)
            # cells with charge that answer at a moment that is not their own reading
            own = np.abs(tt[None] - tk[:, None]) < 3 * w
            wrong = int(np.sum(np.any((emit != 0) & ~own, axis=1)))
            ans = np.zeros(n)
            for k in range(n):
                best = 0.0
                for tau in np.arange(-w, w + 1e-12, w / 5):
                    v = 0.0
                    for b in np.where(bit)[0]:
                        # what cell b's answer adds to sender j's recording at the time tk[k] + d[k, j] + tau
                        v += np.sum(d[k] / d[b] * np.interp(tk[k] + d[k] + tau - d[b], tt, emit[b]))
                    best = max(best, abs(v))
                ans[k] = best
            got = ans > 0.5 * full
            print(f"    {n:3d}                    {seed:3d}   {int(np.sum(got == bit)):3d} of {n:3d}        {ans[bit].min() / full:.3f}                               {ans[~bit].max() / full:.3f}                                       {np.abs(u).max():.1f}                                        {wrong}", flush=True)


def magnet_as_the_element():
    """H119: the user's question: can magnetism or the electrons' spin be the storing material? A
    magnetic grain as one arrow m of fixed length with an easy axis (energy -m_z^2 / 2 in units of
    the anisotropy field H_k), moving by the equation of motion of a magnetization: it turns about
    the field it feels, and friction (alpha) lets it sink towards that field. Time in units of
    1 / (gamma H_k). Four parts.
    (a) The threshold. A field is raised slowly at the angle psi to the easy axis, against m.
    Prediction: m goes over at h = (cos^(2/3) psi + sin^(2/3) psi)^(-3/2) (the known curve of Stoner
    and Wohlfarth, from memory; 0.5 at 45 degrees), within 2 %.
    (b) Coincidence, as in the core memories. At 45 degrees, pulses of 0.35 each, slow (length 30):
    one alone leaves m where it was; two together turn it over and it stays; the same two one
    after the other do nothing.
    (c) The pulse's length, amplitude 0.7 at 45 degrees, friction 0.1. One-signed: no turning for
    lengths up to 0.5, turning for 30 and 100, and between them possibly irregular (the arrow circles
    and where it is when the pulse ends decides; known as precessional switching, from memory).
    Two-signed (a pull and then a push of the same size): none for short pulses (H106); for long
    ones the last half decides, whatever the state before.
    (d) A single free spin (no easy axis, no friction) for comparison: it turns by the pulse's
    area, so there is no threshold (half the size for twice the time does the same), and two
    quarter-turn pulses make a half turn whenever they come, together or apart.
    (Result: (a), (b), (d) as predicted. (c): one-signed pulses turn the arrow from the length 2 up
    and not up to 1, with nothing irregular at the lengths tried; two-signed pulses are irregular at
    the lengths 2 to 5 and the last half decides from 10 up.)"""
    from scipy import constants as C
    def run(m, hfun, alpha, T, dt=0.02, easy=True):
        m = np.array(m, float)
        def rhs(m_, t):
            h = hfun(t) + (np.stack([0 * m_[:, 2], 0 * m_[:, 2], m_[:, 2]], axis=1) if easy else 0.0)
            mxh = np.cross(m_, h)
            return -(mxh + alpha * np.cross(m_, mxh)) / (1 + alpha * alpha)
        low = m[:, 2].copy()
        for k in range(int(T / dt)):
            t = k * dt
            k1 = rhs(m, t); k2 = rhs(m + dt / 2 * k1, t + dt / 2); k3 = rhs(m + dt / 2 * k2, t + dt / 2); k4 = rhs(m + dt * k3, t + dt)
            m = m + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            m /= np.linalg.norm(m, axis=1)[:, None]
            low = np.minimum(low, m[:, 2])
        return m, low
    up = lambda n: np.tile([1e-3, 0.0, 1.0], (n, 1)) / np.sqrt(1 + 1e-6)
    print("(a) field raised slowly at the angle psi to the easy axis")
    print("psi (degrees)   field at which m goes over   (cos^(2/3) + sin^(2/3))^(-3/2)")
    amps = np.arange(0.30, 1.1001, 0.005)
    for psi in (10, 20, 30, 45, 60, 75):
        p = np.radians(psi)
        dirn = np.array([np.sin(p), 0.0, -np.cos(p)])
        m, _ = run(up(len(amps)), lambda t: (amps * min(t / 150.0, 1.0))[:, None] * dirn[None], 1.0, 300.0)
        over = amps[m[:, 2] < 0]
        print(f"   {psi:2d}              {over.min() if len(over) else float('nan'):.3f}                        {(np.cos(p) ** (2 / 3) + np.sin(p) ** (2 / 3)) ** -1.5:.4f}", flush=True)
    d45 = np.array([np.sin(np.pi / 4), 0.0, -np.cos(np.pi / 4)])
    hump = lambda t, t0, L: np.exp(-(t - t0) ** 2 / (2 * L * L))
    print("(b) pulses of 0.35 at 45 degrees, length 30, friction 0.1")
    for name, f in (("one pulse alone", lambda t: 0.35 * hump(t, 150, 30)), ("two together", lambda t: 0.70 * hump(t, 150, 30)), ("the two, one after the other", lambda t: 0.35 * hump(t, 150, 30) + 0.35 * hump(t, 450, 30))):
        m, low = run(up(1), lambda t: f(t) * d45[None], 0.1, 900.0)
        print(f"   {name:30s} lowest m_z on the way {low[0]:+.3f}   m_z at the end {m[0, 2]:+.3f}", flush=True)
    print("(c) amplitude 0.7 at 45 degrees, friction 0.1: m_z at the end")
    print("pulse length   one-signed, from up   two-signed (pull, then push against up): from up   from down   two-signed the other way round: from up   from down")
    Ls = np.array([0.1, 0.3, 0.5, 1.0, 2.0, 3.0, 5.0, 10.0, 30.0, 100.0])
    two = lambda t, L: (t / L) * np.exp(-(t / L) ** 2 / 2) * np.exp(0.5)
    res = []
    for L in Ls:
        T = 12 * L + 150.0
        row = []
        for start, f in ((1, lambda t, L=L: 0.7 * hump(t, 6 * L, L)), (1, lambda t, L=L: 0.7 * two(t - 6 * L, L)), (-1, lambda t, L=L: 0.7 * two(t - 6 * L, L)), (1, lambda t, L=L: -0.7 * two(t - 6 * L, L)), (-1, lambda t, L=L: -0.7 * two(t - 6 * L, L))):
            m, _ = run(start * up(1), lambda t: f(t) * d45[None], 0.1, T, dt=min(0.02, L / 20))
            row.append(m[0, 2])
        res.append(row)
        print(f"   {L:6.1f}        {row[0]:+.2f}                 {row[1]:+.2f}                                               {row[2]:+.2f}        {row[3]:+.2f}                                    {row[4]:+.2f}", flush=True)
    print("(d) a free spin, no easy axis and no friction: m_z after pulses across it")
    x = np.array([1.0, 0.0, 0.0])
    box = lambda t, t0, L: 1.0 if t0 <= t < t0 + L else 0.0
    for name, f, T in (("a quarter turn's area (pi / 2), size 1 for the time pi / 2", lambda t: 1.0 * box(t, 1, np.pi / 2), 10),
                       ("the same area, half the size for twice the time", lambda t: 0.5 * box(t, 1, np.pi), 10),
                       ("two such pulses together (size 2)", lambda t: 2.0 * box(t, 1, np.pi / 2), 10),
                       ("two such pulses, the second 50 later", lambda t: 1.0 * box(t, 1, np.pi / 2) + 1.0 * box(t, 51, np.pi / 2), 60),
                       ("two quarter turns' area at a hundredth of the size, for 200 times the time", lambda t: 0.01 * box(t, 1, 100 * np.pi), 400)):
        m, _ = run(np.array([[0.0, 0.0, 1.0]]), lambda t: f(t) * x[None], 0.0, T, dt=0.005 if T < 100 else 0.02, easy=False)
        print(f"   {name:62s} m_z = {m[0, 2]:+.4f}", flush=True)
    g = C.physical_constants["electron gyromag. ratio"][0]
    for bk in (0.01, 0.1, 1.0):
        u = 1 / (g * bk)
        print(f"anisotropy field {bk} tesla: the unit of time is {u * 1e12:.1f} ps; the arrow's own turning has the frequency {g * bk / (2 * np.pi) / 1e9:.1f} GHz; a pulse of length 10 units lasts {10 * u * 1e12:.0f} ps and is {10 * u * C.c * 100:.2f} cm long as light, {10 * u * 6000 * 1e6:.2f} micrometres as sound at 6000 m/s (from memory)")


def sound_and_a_bias_field():
    """H120: sound chooses the place, a weak steady field chooses the direction. Sound carries no
    magnetic field, but a strain along a grain's easy axis changes how strongly the axis holds
    (energy -(1 - e(t)) m_z^2 / 2, e the strain's effect; magnetostriction). Lowering the hold does
    not push the arrow either way, so it cannot write by itself; with a steady field of 0.3 at 45
    degrees over the whole block, below the grain's threshold 0.5, the arrow goes over where the
    hold is lowered enough: the threshold is 0.5 (1 - e), under 0.3 when e is over 0.4. (The scheme
    of heat-assisted magnetic recording, with sound in the place of heat; from memory.)
    Predictions, written before the run. (a) The steady field alone does nothing. (b) Slow strain
    pulses of e = 0.25 each: one does nothing, two together turn the grain and it stays, the two
    apart do nothing. (c) Without the steady field no strain turns it, however strong (e = 0.9).
    (d) Scanning e with the field on: the grain turns from e = 0.42 up and not at 0.38 or below.
    (e) The steady field's direction decides what is written: with the field the other way a grain
    that is down goes up, and a field that favours the present state changes nothing. (f) Strain
    pulses that swing both ways (a squeeze and then a stretch, e = +-0.5): only the half that lowers
    the hold matters; they turn the grain when each half lasts 10 units or more, not when 1 or
    less."""
    def run(m, hfun, efun, alpha, T, dt=0.02):
        m = np.array(m, float)
        def rhs(m_, t):
            h = hfun(t) + (1 - efun(t)) * np.array([0.0, 0.0, 1.0]) * m_[2]
            mxh = np.cross(m_, h)
            return -(mxh + alpha * np.cross(m_, mxh)) / (1 + alpha * alpha)
        for k in range(int(T / dt)):
            t = k * dt
            k1 = rhs(m, t); k2 = rhs(m + dt / 2 * k1, t + dt / 2); k3 = rhs(m + dt / 2 * k2, t + dt / 2); k4 = rhs(m + dt * k3, t + dt)
            m = m + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            m /= np.linalg.norm(m)
        return m[2]
    up = np.array([1e-3, 0.0, 1.0]) / np.sqrt(1 + 1e-6)
    d45 = np.array([np.sin(np.pi / 4), 0.0, -np.cos(np.pi / 4)])       # against "up"
    bias = lambda sgn: (lambda t: sgn * 0.3 * min(t / 50.0, 1.0) * d45)
    none = lambda t: 0.0 * d45
    hump = lambda t, t0, L: np.exp(-(t - t0) ** 2 / (2 * L * L))
    two = lambda t, L: (t / L) * np.exp(-(t / L) ** 2 / 2) * np.exp(0.5)
    rows = (("(a) the steady field alone", up, bias(1), lambda t: 0.0, 400),
            ("(b) field and one strain pulse of 0.25", up, bias(1), lambda t: 0.25 * hump(t, 200, 30), 500),
            ("(b) field and two together (0.5)", up, bias(1), lambda t: 0.5 * hump(t, 200, 30), 500),
            ("(b) field and the two, one after the other", up, bias(1), lambda t: 0.25 * hump(t, 200, 30) + 0.25 * hump(t, 500, 30), 800),
            ("(c) no field, strain 0.5", up, none, lambda t: 0.5 * hump(t, 200, 30), 500),
            ("(c) no field, strain 0.9", up, none, lambda t: 0.9 * hump(t, 200, 30), 500),
            ("(e) grain down, field the other way, strain 0.5", -up, bias(-1), lambda t: 0.5 * hump(t, 200, 30), 500),
            ("(e) grain down, field as before (favours down), strain 0.5", -up, bias(1), lambda t: 0.5 * hump(t, 200, 30), 500))
    for name, m0, hf, ef, T in rows:
        print(f"{name:62s} m_z at the end {run(m0, hf, ef, 0.1, T):+.3f}", flush=True)
    print("(d) strain's size with the field on:   " + "   ".join(f"{e_:.2f}: {run(up, bias(1), lambda t, e_=e_: e_ * hump(t, 200, 30), 0.1, 500):+.2f}" for e_ in (0.30, 0.35, 0.38, 0.42, 0.45, 0.50)), flush=True)
    print("(f) squeeze and stretch, +-0.5, field on; length of each half:   " + "   ".join(f"{L:g}: {run(up, bias(1), lambda t, L=L: 0.5 * two(t - 100 - 6 * L, L), 0.1, 250 + 12 * L, dt=min(0.02, L / 20)):+.2f}" for L in (0.3, 1.0, 3.0, 10.0, 30.0)), flush=True)
    print("    the same with the stretch first:                             " + "   ".join(f"{L:g}: {run(up, bias(1), lambda t, L=L: -0.5 * two(t - 100 - 6 * L, L), 0.1, 250 + 12 * L, dt=min(0.02, L / 20)):+.2f}" for L in (0.3, 1.0, 3.0, 10.0, 30.0)), flush=True)


def grains_in_the_stream(seeds=(121, 1)):
    """H121: real grains in the stream. The block of H115 (98 senders on the faces, sound pulses that
    swing both ways, writes one pulse length apart) with the storing material of H120 at every
    place: a magnetic grain whose hold on its easy axis is lowered by the strain, in a steady field
    of 0.3 at 45 degrees. The strain's effect is scaled so that the full sum at a target lowers the
    hold by 0.4 / 0.6 = 0.667: the grain's threshold (0.4, H120) is then at 0.6 of the sum, the
    share of H115. Grains at the targets and at random other points follow the equation of motion
    through the whole stream. The pulse's width is 10 or 30 of the grain's time units.
    Predictions, written before the run. A single write on a quiet block turns its target at both
    widths. In the stream of forty: with the width 30 the grains do what the ideal threshold of H115
    did (40 of 40 turned, none of the other points); with the width 10 a grain is above its
    threshold for only a few of its own time units, so some targets are not turned (at least 30
    of 40 are), and no other point is: a grain's slowness can only make stray turning rarer."""
    g_ = np.linspace(0, 1, 5)
    S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
    N, w, full = len(S), 0.01, 0.4 / 0.6
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    d45 = np.array([np.sin(np.pi / 4), 0.0, -np.cos(np.pi / 4)])
    print("pulse width in the grain's time units   writes   set   targets turned   (by an ideal threshold)   other points turned   (by an ideal threshold)   of")
    for seed in seeds:
        rng = np.random.default_rng(seed)
        T_all = 0.25 + 0.5 * rng.random((40, 3))
        pts = 0.25 + 0.5 * rng.random((100, 3))
        pts = pts[np.min(np.linalg.norm(pts[:, None, :] - T_all[None], axis=2), axis=1) > 5 * w]
        for nw in (1, 40):
            T = T_all[:nw]
            P = np.concatenate([T, pts])
            dT = np.linalg.norm(T[:, None, :] - S[None], axis=2)
            dP = np.linalg.norm(P[:, None, :] - S[None], axis=2)
            tk = 2.0 + 0.01 * np.arange(nw)
            arr = ((tk[:, None] - dT)[None] + dP[:, None, :]).reshape(len(P), -1)
            amp = (dT[None] / dP[:, None, :]).reshape(len(P), -1)
            tt = np.arange(0.9, 3.6, w / 5)
            E = np.zeros((len(P), len(tt)))
            for p in range(len(P)):
                for i0 in range(0, len(tt), 300):
                    E[p, i0:i0 + 300] = np.sum(amp[p][None] * shape((tt[i0:i0 + 300, None] - arr[p][None]) / w), axis=1)
            E *= full / N                                            # the lowering of the hold; 0.667 at a target's moment
            ideal = E.max(axis=1) >= 0.4
            for width in (10.0, 30.0):
                scale = width / w                                    # grain time units for one unit of the block's time
                dt = 0.05
                m = np.tile([1e-3, 0.0, 1.0], (len(P), 1)) / np.sqrt(1 + 1e-6)
                def rhs(m_, tau):
                    x = (tau - 60.0) / scale / (w / 5)               # the stream begins after the steady field has been raised
                    i = int(np.clip(np.floor(x), 0, len(tt) - 2))
                    f = min(max(x - i, 0.0), 1.0)
                    e = (1 - f) * E[:, i] + f * E[:, i + 1] if x >= 0 else 0.0 * E[:, 0]
                    h = 0.3 * min(tau / 50.0, 1.0) * d45[None] + np.stack([0 * m_[:, 2], 0 * m_[:, 2], (1 - e) * m_[:, 2]], axis=1)
                    mxh = np.cross(m_, h)
                    return -(mxh + 0.1 * np.cross(m_, mxh)) / 1.01
                for k in range(int((60.0 + (tt[-1] - tt[0]) * scale + 150.0) / dt)):
                    tau = k * dt
                    k1 = rhs(m, tau); k2 = rhs(m + dt / 2 * k1, tau + dt / 2); k3 = rhs(m + dt / 2 * k2, tau + dt / 2); k4 = rhs(m + dt * k3, tau + dt)
                    m = m + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
                    m /= np.linalg.norm(m, axis=1)[:, None]
                turned = m[:, 2] < 0
                print(f"    {width:4.0f}                                   {nw:2d}      {seed:3d}   {int(turned[:nw].sum()):2d} of {nw:2d}         {int(ideal[:nw].sum()):2d}                       {int(turned[nw:].sum()):2d}                     {int(ideal[nw:].sum()):2d}                      {len(pts)}", flush=True)


def reduced_mass_first():
    """H133: the reduced mass first. H122 left the muonic ions 0.02 to 0.05 short in the coefficient
    (6015, 1707, 823 micro-units for pp-mu, dd-mu, tt-mu) and called it the next order. Part of the
    next order can be had exactly. With the light particle's place counted from the midpoint of
    the two equal nuclei the kinetic energy has no cross term: it is the nuclei's -grad_R^2 / M
    plus the light particle's with the reduced mass m_r = m / (1 + m / 2M). So "nuclei at rest"
    should be solved with m_r, not m: every energy of the curve is then s = 1 / (1 + m / 2M) times
    as large and every length 1 / s, U_s(R) = s U(s R), and the vibration on it is s times the
    vibration on the old curve with nuclei of mass M / s = M + m / 2: each nucleus carries half the
    cloud. The midpoint term (1/4) <-grad_r^2> of H122 is then counted to all orders and only the
    cloud's change with the nuclei, <-grad_R^2>, is added:
        E = s Evib[ U + <-grad_R^2> / (M + m/2) ;  nuclei of mass M + m/2 ].
    Predictions, written before the run (from a rough reckoning by hand for pp-mu): the remainders
    published - computed shrink from -6015, -1707, -823 micro-units to between -1200 and -2400
    for pp-mu, -300 and -700 for dd-mu, -150 and -350 for tt-mu; they stay negative (what is
    left, the cloud's lagging behind the nuclei, can only lower the energy); H2+ and D2+ stay
    within 2 micro-units."""
    adiabatic_coefficient(third=True)


def lag_of_the_cloud():
    """H134: the cloud's lag, computed. H133 read a remainder of 0.054 (m/M)^1.5 off the numbers and
    took it for the cloud's lagging behind the moving nuclei. The lag can be computed with nothing
    fitted. As the nuclei move apart at the rate dR/dt the cloud is not quite the cloud of resting
    nuclei: the term -(2/M) (d psi / dR) (d chi / dR) of the nuclei's kinetic energy mixes in the
    other states n of the light particle, and to second order lowers the energy by
        (4 / M^2) * sum over R of a(R) (d chi / dR)^2,   a(R) = sum_n |<n| d psi_0 / dR>|^2 / (E_n - E_0),
    chi the vibration. a(R) is found from the states of the same set of Gaussians that gave the
    curve (their overlap with the cloud at R + d and R - d), and it is checked that those states
    hold the whole of d psi_0 / dR (the sum of the squares against <-grad_R^2>'s radial part).
    Predictions, written before the run. a(R) is about 0.15 at the bond length (the size that the
    pp-mu remainder asks for by a rough reckoning). The computed lag is within 20 % of the
    remainders of H133 for the three muonic ions (-2149, -724, -381 micro-units), and within 30 %
    of the differences between the first excited and the lowest vibration found there for H2+ and
    D2+ (-1.06 and -0.45). With the lag added, H2+ and D2+ differ from the published energies by
    the same amount for both ions and both levels within 0.3 micro-units (the curve's error)."""
    adiabatic_coefficient(third=True, lag=True)


def second_order_whole():
    """H135: the whole second order. H134 computed one part of the second order of the nuclei's
    motion, the lag (the part with the vibration's slope), and was left with 0.09 (m/M)^2 for the
    three muonic ions. The second order has two more parts. Writing the nuclei's kinetic energy on
    cloud times vibration, psi_0 u / R, as -(1/M) [psi_0 u'' + 2 psi_0' u' + W psi_0 u] with
    W psi_0 = d^2 psi_0 / dR^2 - L_perp^2 psi_0 / R^2 (the cloud's change as the nuclei part and
    as their axis turns), the second order is
        -(1/M^2) sum_n |<n|W psi_0> u + 2 <n|psi_0'> u'|^2 / (E_n - E_0)
          = -(1/M^2) [ c2(R) u^2 + 4 b(R) u u' + 4 a(R) u'^2 ]:
    a standing part c2, a mixed part b, and the lag a of H134. Far apart, the cloud is an atom's
    and W psi_0 = (1/4) grad^2 psi_0, for which c2 = 1/8 exactly (the sum is the second-order energy
    of a change of the charge): the 0.125 (m/M)^2 that the treatment was known to lack there.
    Predictions, written before the run. c2 tends to 0.125 far apart (within 5 % at R = 12). At
    the bond length it is between 0.07 and 0.11. The standing and mixed parts together meet what
    H134 left for the muonic ions, -1114, -294, -133 micro-units, within 25 %. For H2+ and D2+
    they are under 0.05 micro-units and change nothing."""
    adiabatic_coefficient(third=True, lag=True, whole=True)


def tritium_ion_foretold():
    """H137: a level foretold. With the curve, the reduced mass, the cloud's change, its lag, the
    standing and mixed second order and the denominators' first correction, the four published
    levels of H2+ and D2+ differ from the computed ones by -0.92, -1.07 (H2+, v = 0, 1) and -0.90,
    -1.02 (D2+): the error of our curve, the same for both ions. The same chain is run for T2+
    (two tritons and an electron, triton mass 5496.92158 electron masses as in our table), whose
    published energy we have not looked up. Foretold, before looking: the published lowest level
    of T2+ is the computed one less 0.91 micro-units, within 0.05; and the first excited level the
    computed one less 1.00, within 0.08. The numbers are printed, and then a published value is
    looked for.

    Second part, the ladder (written after the two levels above were compared and before any
    higher level was): the source (arXiv:2507.12243, tables I and III) lists the vibration's whole
    ladder for T2+. The remainder is the curve's error, which so far grew by 0.095 micro-units a
    step. Foretold: published less computed is -0.891 - 0.095 v micro-units within 0.10 for
    v = 2 to 6 (so -1.08, -1.18, -1.27, -1.37, -1.46); for v = 7 to 16 no figure is foretold
    beyond that it stays between -0.9 and -4. The vibration's grid error is taken out by two grid
    sizes (it would otherwise reach 0.1 micro-units by v = 10)."""
    adiabatic_coefficient(third=True, lag=True, whole=True)


def lag_denominators():
    """H136: the nuclei's energy in the lag's denominators. H135 was left with +311, +79, +35
    micro-units for the muonic ions (+0.025 (m/M)^2) when all three parts of the second order were
    counted, and named a missing term of that order and sign: the lag was computed with the
    electronic gap alone below the line, and the nuclei's own energy in the in-between states makes
    the gap larger. Exactly, the denominator is gap(R) + K with K the vibration's own operator on
    the lowest curve less its energy (K u = 0); to first order in K the lag is smaller by
        (4 / M^2) sum_n < f_n u' | K | f_n u' >,   f_n = <n| psi_0'> / gap_n.
    Taking the f_n as slowly changing beside the vibration (their own slopes left out), this is
        (4 / M^2) * sum over R of a2(R) [ u''^2 / M + (U(R) - E) u'^2 ],   a2 = sum_n <n|psi_0'>^2 / gap_n^2.
    Predictions, written before the run (from the rough figure in H135: vibration's quantum over
    the mean gap): +95 micro-units for pp-mu, +28 for dd-mu, +13 for tt-mu, each within a factor
    1.5; so about a third of what H135 left, and the account stays open by about +200, +50, +20.
    For H2+ and D2+ under 0.05 micro-units."""
    adiabatic_coefficient(third=True, lag=True, whole=True)


def ladders_against_the_line():
    """H140: the ladders of H2+, D2+ and HD+ against the T2+ line. H139 read the small leftover of
    HD+ (+0.001 to +0.012 micro-units above the T2+ line) as "where like nuclei of that mass
    should sit", from two levels each of H2+ and D2+ (0.011 to 0.013 and 0.000 to 0.005 above the
    line), and named the test: the whole ladders. Published levels: Karr and Hilico,
    arXiv:quant-ph/0701139, tables 2, 4 and 6 (J = 0), with their masses (proton 1836.15267261,
    deuteron 3670.4829652); the line is the T2+ remainder of H137 against the level's energy,
    now drawn as a smooth curve through its 17 points (H138 and H139 joined them by straight
    pieces, which can be 0.0015 off). Predictions, written before the comparison: H2+ lies
    between +0.005 and +0.03 micro-units above the line at every level from v = 0 to 9; D2+
    between -0.003 and +0.010 from v = 0 to 12, with a mean under a third of that of H2+; HD+
    with all the unlike parts between -0.01 and +0.02 from v = 5 to 10 (v = 0 to 4 gave +0.001
    to +0.012)."""
    adiabatic_coefficient(third=True, lag=True, whole=True, far=7.0, unlike=True)


def ladders_finer_curve():
    """H140, second part: is the scatter our curve? Level to level the four ladders scatter about
    the T2+ line by some 0.005 micro-units (root mean square about their own means: H2+ 0.0045,
    HD+ 0.0039, D2+ 0.0015), and H140 said, untested, that this is the size at which our curve,
    computed every 0.1 in R and joined smoothly, can be trusted. Test: the curve and all the
    parts computed every 0.05 out to R = 7. Prediction, written before the run: the scatter of
    H2+ and of HD+ falls below 0.002, and the means stay within 0.002 of +0.0020, +0.0001,
    +0.0053. If it does not fall the cause is elsewhere; the count of Gaussians kept, which can
    jump from one R to the next, is printed for that case."""
    adiabatic_coefficient(third=True, lag=True, whole=True, far=7.0, unlike=True, step=0.05)


def ladders_other_cut():
    """H140, third part: is the scatter the count of Gaussians kept? With the curve computed twice
    as finely the scatter did not fall and its pattern from level to level stayed (H2+: +0.006,
    +0.008, +0.001, +0.004, -0.001, -0.003, -0.006 against +0.007, +0.011, +0.002, +0.007,
    +0.001, -0.001, -0.006), so it sits at fixed places in R. Next suspect: of the Gaussians,
    those nearly expressible by the others are dropped (below 1e-10 of the largest), and the count
    kept changes 42 times along the curve; each change can leave a small step in the curve's
    error. Test: the same with the limit at 1e-9 (the steps then fall elsewhere). Prediction,
    written before the run: the pattern changes, the off-the-line values of H2+ and of HD+
    moving by at least 0.003 (root mean square, level by level) against the run with 1e-10,
    while the means stay within 0.003 of +0.0020, +0.0001, +0.0053. If the pattern stays, this
    suspect is cleared as well."""
    adiabatic_coefficient(third=True, lag=True, whole=True, far=7.0, unlike=True, cut=1e-9)


def ladders_tighter_cut():
    """H140, fourth part: the counter-test. With the limit for dropping near-dependent Gaussians
    at 1e-9 instead of 1e-10 the scatter of the ladders about the T2+ line rose from 0.0045,
    0.0015, 0.0039 (H2+, D2+, HD+) to 0.0163, 0.0056, 0.0106 and its pattern changed altogether,
    so the scatter is the dropping. Then keeping more should lower it. Test: the limit at 1e-11
    and at 1e-12. Prediction, written before the run: at 1e-11 the scatter of H2+ and of HD+
    falls below 0.003 and the curve's lowest point comes nearer the published -0.602634619 than
    the 0.92 micro-units it is off now; at 1e-12 we do not foretell (round-off in the nearly
    dependent functions may take over)."""
    for cut in (1e-11, 1e-12):
        adiabatic_coefficient(third=True, lag=True, whole=True, far=7.0, unlike=True, cut=cut)


def unlike_denominators():
    """H141: the nuclei's energy in the unlike term's denominators. With more of the Gaussians
    kept (limit 1e-12) the ladders are smooth enough to show that HD+ sits +0.0047 micro-units
    above the T2+ line at every level (+0.002 to +0.007, scatter 0.0012), where H2+ runs from
    +0.007 down to -0.003 and D2+ from +0.002 to -0.001. H140 named a candidate: as for the lag
    (H136), the nuclei's own energy belongs in the denominators of the unlike term's moving part,
    which makes it smaller by kappa^2 * integral of a2u(R) [ u''^2 / M + (U - E) u'^2 ],
    a2u = sum_n p_n^2 / gap_n^2. Prediction, written before the run (from H136, where the like
    correction was +0.005 for H2+ at both levels, 1 % of the lag at v = 0 and not growing with
    it): about +0.001 at every level of HD+ (between +0.0005 and +0.002); so it accounts for at
    most a third of the +0.0047 and HD+ stays more than +0.003 above the line on average."""
    adiabatic_coefficient(third=True, lag=True, whole=True, far=7.0, unlike=True, cut=1e-12)


def unlike_up_the_ladder():
    """H143: how far up the HD+ ladder the count holds. The standing part of the unlike term has
    the gap between the even and the odd cloud below the line, and that gap closes as the nuclei
    part (c' is 1.4 at the bond length, 28 at R = 7); in the end the cloud goes over to the
    heavier nucleus and a count in powers of (1/M_1 - 1/M_2) must fail. Where? Test: the published
    HD+ levels up to v = 19 (arXiv:quant-ph/0701139) against the T2+ line taken from 30 published
    levels (arXiv:2507.12243), limit 1e-12, the curve and all parts computed every 0.1 out to
    R = 12. Predictions, written before the run: HD+ stays within 0.02 micro-units of the line
    up to the level whose vibration reaches R = 7; beyond that the standing part grows fast (to
    the order of a micro-unit) and overdoes it, so that by the level reaching R = 9 HD+ is off
    the line by more than 0.1, on the positive side. The T2+ ladder itself, between v = 17 and
    29, is foretold to stay smooth (neighbours within 0.06) as far as its levels stay inside
    R = 10."""
    adiabatic_coefficient(third=True, lag=True, whole=True, far=12.0, unlike=True, cut=1e-12, high=True)


def standing_denominator():
    """H144: the nuclei's energy in the standing part's denominator. Up the HD+ ladder (H143) the
    levels drift above the T2+ line, +0.005 at the bottom, +0.019 at v = 16, +0.025, +0.039 and
    +0.112 at v = 17, 18, 19: the standing part of the unlike term overdone by 7 to 9 % near the
    top. Candidate named there: the gap to the odd cloud, which stands below the line, closes to
    about 1e-3 at R = 9 to 10, no more than the vibration's own quantum, and the nuclei's own
    energy must be added to it. To first order, for the lowest odd state alone (it carries nearly
    all of c' far out), the standing part s_1 u / gap_1 costs the nuclei (1/M) integral of
    (d/dR [s_1 / gap_1])^2 u^2, so the term is smaller by kappa^2 / M times that. Predictions,
    written before the run (rough figure: the share is 0.8 / (M gap_1), with gap_1 = 4 R exp(-R-1),
    so 3 % at R = 7, 10 % at R = 8.2, 20 % at R = 9, 50 % at R = 10): under 0.001 micro-units
    for v up to 8; +0.010 to +0.025 at v = 16 and +0.02 to +0.05 at v = 17, bringing v = 12 to
    17 to within 0.01 of the +0.005 the lower levels show; at v = 18 and 19 the first
    correction is too much (it is no longer small) and overshoots."""
    adiabatic_coefficient(third=True, lag=True, whole=True, far=12.0, unlike=True, cut=1e-12, high=True)


def unlike_muonic_foretold():
    """H145: the muonic ions with unlike nuclei, foretold. Everything needed is now built: the
    chain for like nuclei of mass 2 mu (left with +127, +21, +6 micro-units for pp-mu, dd-mu,
    tt-mu), and the unlike term in its parts with their first corrections. Here kappa is some
    two hundred times larger than in HD+ (kappa^2 = 7.9e-4 for pd-mu against 1.9e-8), so this
    tries the count in powers of (1/M_1 - 1/M_2) where it is no longer small. The published
    energies of pd-mu, pt-mu and dt-mu have not been looked up (the source of our three like
    ions, arXiv:1008.3010, is expected to list them). Foretold, before the run and the lookup:
    the unlike parts together are between -300 and -1500 micro-units for pd-mu and pt-mu and
    between -30 and -150 for dt-mu; and the published energy is the computed one (all parts)
    plus what like nuclei of that mass are left with (read between the three like ions by a
    power of the mass: about +60, +45, +12), within 40 micro-units for pd-mu and pt-mu and
    within 5 for dt-mu. The fourth order in kappa, not computed, is put at half a per cent of
    the second, 5 to 20 micro-units for the two with a proton: that is why the wide margin."""
    adiabatic_coefficient(third=True, lag=True, whole=True, far=12.0, unlike=True, cut=1e-12, high=True)


def two_curves_together():
    """H146: the even and the odd curve solved together. H145 found the count in powers of
    (1/M_1 - 1/M_2) broken for the muonic ions with unlike nuclei, the gap to the odd cloud being
    smaller than the nuclei's own energy where the standing part lives, and wrote down, before
    this was built: the vibration solved on the two curves together, coupled by the unlike term,
    gives the three effects (-1221, -2200, -144 micro-units for pd-mu, pt-mu, dt-mu) within 10 %.
    Built here: two vibrations chi_g, chi_u on the even curve and on the odd one (the even curve
    plus the gap), coupled by kappa [ p(R) d/dR + s(R) ] with p and s the lowest odd state's
    amplitudes of H139; the other odd states are left to the second order. Not in it: the odd
    curve's own first-order term (the even one's is used), and the like parts of second order
    between the two curves. A check is built in, foretold before the run: for HD+ at v = 0 the
    two curves together give what the count gave where it worked, -0.077 micro-units, within
    3 %."""
    adiabatic_coefficient(third=True, lag=True, whole=True, far=12.0, unlike=True, cut=1e-12, high=True)


def odd_curve_own_term():
    """H147: the odd curve's own first-order term. In H146 the odd curve was the even one plus the
    gap, with the even cloud's <-grad_R^2> / M on both; the two curves together then gave 1.35,
    1.30, 1.19 times the true effect of the nuclei being unlike in pd-mu, pt-mu, dt-mu. Here the
    odd cloud's own <-grad_R^2> is computed (its change as the nuclei part and as their axis
    turns, as H122 did for the even cloud) and put on the odd curve. Predictions, written before
    the run: the odd cloud, with a node between the nuclei, changes more as they move, so its
    bracket is larger than the even cloud's by 0.05 to 0.5 at R = 2 to 4; the odd curve then
    lies higher, mixes less, and the ratios fall below 1.25, 1.22, 1.15, but not to within
    10 % for the two ions with a proton (the other odd states' share is still overdone); the
    HD+ check is unmoved within 1 %. We are not sure of the sign of the first of these.

    Second part, a fault of ours in the unlike term's scale (found on thinking it over, after the
    first run): since H133 the chain works in lengths shortened by s = 1 / (1 + m / 4 mu) (the
    reduced mass first); there the like terms carry 1 / (M + m/2) and an overall s, and the
    unlike term must carry kappa s likewise. We had put kappa, so every unlike part was too large
    by 1 / s^2: 0.04 % in HD+ (nothing in the figures given), but 8.6, 7.7 and 4.8 % in pd-mu,
    pt-mu and dt-mu. Foretold before the rerun: the ratios 1.284, 1.244, 1.157 become 1.18,
    1.16, 1.10 within 0.01."""
    adiabatic_coefficient(third=True, lag=True, whole=True, far=12.0, unlike=True, cut=1e-12, high=True)


def two_curves_up_the_ladder():
    """H148: the two curves together, tried where the answer is known. For the muonic ions the
    two curves together (H146, H147) still give 10 to 18 % too much, but there the "true effect"
    leans on a reading between three ions. Up the HD+ ladder there is no such weakness: the
    published levels are good to 14 figures, the line is known, and the count in powers of
    (1/M_1 - 1/M_2) wore thin near the top (H143: +0.019, +0.024, +0.039, +0.112 micro-units off
    the line at v = 16, 17, 18, 19, where the low levels sit at +0.005), its first correction
    overshooting at v = 19 (H144). If the two curves solved together are the right remedy, they
    take that drift away. Foretold before the run: with the two curves together (the odd curve's
    own term, kappa scaled) and the other odd states by second order, every HD+ level from
    v = 0 to 19 lies between -0.003 and +0.013 micro-units from the line, v = 17, 18 and 19
    included."""
    adiabatic_coefficient(third=True, lag=True, whole=True, far=12.0, unlike=True, cut=1e-12, high=True)


def two_curves_other_limit():
    """H148, second part: the same with the limit for linear dependence at 1e-11 instead of 1e-12
    (the setting that undid H135's standing part, H142). Foretold: no level's distance from the
    line moves by more than 0.002 micro-units (the scatter H140 found between these two limits),
    and all twenty stay within 0.006."""
    adiabatic_coefficient(third=True, lag=True, whole=True, far=12.0, unlike=True, cut=1e-11, high=True)


def other_odd_states_moving():
    """H149: the other odd states' moving part with the nuclei's energy in its denominators. After
    H147 the unlike effect in pd-mu, pt-mu, dt-mu is still 222, 344 and 15 micro-units too large,
    which is the size of "the other odd states" (-216, -388, -25), counted by a second order
    without the nuclei's energy in the denominators. For the moving part of them the first
    correction can be had from what is already computed (H141's sum of p^2 / gap^2 less the
    lowest odd state's). Foretold before the run: the lowest odd state holds about a third of
    the sum rule at R = 2 (the third is from memory of that line's strength, not computed
    before), so the other states carry 0.6 to 0.75 of the moving part: -65, -130, -11 within a
    quarter; their denominators' correction is relatively smaller than the whole's 30 % (their
    gaps are larger): +8 to +20, +15 to +40, +1 to +3. So it closes at most a tenth of what is
    over, and the ratios stay above 1.16, 1.14, 1.08: the standing part of the other states is
    where the rest must be looked for. HD+ check: moved by less than 0.0005."""
    adiabatic_coefficient(third=True, lag=True, whole=True, far=12.0, unlike=True, cut=1e-12, high=True)


def two_curves_dt():
    """H150: the two curves together on the other ion whose published levels we hold, DT+ (13
    levels, v = 0 to 12; H138 had them within 0.007 micro-units of the line by the count, with
    the coarser settings of that day). The nuclei are less unlike than in HD+ (kappa^2 a ninth),
    so the test is a weak one, and is set down as a check of consistency, not as a new finding.
    Foretold before the run: the two curves differ from the count by less than 0.002 at every
    level, and all thirteen lie within 0.004 of the line."""
    adiabatic_coefficient(third=True, lag=True, whole=True, far=12.0, unlike=True, cut=1e-12, high=True)


def _whole_blocks(h, n, r_lo=0.0, cut=1e-12, mend=False):
    """The pieces of the whole problem (H151) on a grid R_k = r_lo + h (k + 1), k = 0 .. n - 1: at
    each R the larger set of round Gaussians on the axis (the one the chain's curve is made of),
    split into combinations even and odd under the mirror through the midpoint, the nearly
    dependent ones dropped in each (limit `cut`), and turned so that the light particle's energy
    with the nuclei at rest is diagonal. Kept per R: those energies, <L^2> (the cloud turning with
    the axis) and the turning part of grad_R . grad_r; per pair of neighbouring R: the overlaps of
    the functions at the one with the functions at the other, and of d/dz between them. All in
    closed form; no differences are taken here.
    With `mend` (H153) also kept per R: the lowest even state at R + h and at R - h found in the very
    same combinations of Gaussians as at R (H142's second mend), as its overlaps with the states at
    R ("ap", "am"); where that cannot be done (the smallest R) they are left out."""
    from scipy.special import erf
    from scipy.linalg import eigh as geigh
    F0 = lambda x: np.where(x < 1e-12, 1.0, 0.5 * np.sqrt(np.pi / np.maximum(x, 1e-300)) * erf(np.sqrt(np.maximum(x, 0.0))))
    big_n = 0.04 * 1.9 ** np.arange(20)
    big_x = np.array([0.06, 0.15, 0.4, 1.0, 2.5, 6.0])
    fr = [(-1.0, big_n), (1.0, big_n)] + [(f_, big_x) for f_ in (0.0, -0.25, 0.25, -0.5, 0.5, -0.75, 0.75, -1.3, 1.3, -1.6, 1.6)]
    a = np.concatenate([e_ for f_, e_ in fr])
    f = np.concatenate([np.full(len(e_), f_) for f_, e_ in fr])
    N = len(a)
    p = a[:, None] + a[None]
    mu = a[:, None] * a[None] / p
    pref = (np.pi / p) ** 1.5
    cols_e, cols_o = [], []
    for j in range(N):
        if f[j] == 0.0:
            v = np.zeros(N); v[j] = 1.0; cols_e.append(v)
        elif f[j] > 0:
            jm = int(np.nonzero((f == -f[j]) & (a == a[j]))[0][0])
            v = np.zeros(N); v[j] = v[jm] = np.sqrt(0.5); cols_e.append(v)
            v = np.zeros(N); v[j] = np.sqrt(0.5); v[jm] = -np.sqrt(0.5); cols_o.append(v)
    Ce, Co = np.array(cols_e).T, np.array(cols_o).T
    out, prev = [], None
    def mats(R):
        z = f * R / 2
        d2 = (z[:, None] - z[None]) ** 2
        S = pref * np.exp(-mu * d2)
        Pz = (a[:, None] * z[:, None] + a[None] * z[None]) / p
        Hg = mu * (3 - 2 * mu * d2) * S
        for zc in (-R / 2, R / 2):
            Hg = Hg - 2 * np.pi / p * np.exp(-mu * d2) * F0(p * (Pz - zc) ** 2)
        return z, S, Hg
    for k in range(n):
        R = r_lo + h * (k + 1)
        z, S, Hg = mats(R)
        Xs, es, raw = [], [], []
        for Cp in (Ce, Co):
            s_, U_ = np.linalg.eigh(Cp.T @ S @ Cp)
            keep = s_ > cut * s_.max()
            X = Cp @ (U_[:, keep] / np.sqrt(s_[keep]))
            hh_ = X.T @ Hg @ X
            e_, C_ = np.linalg.eigh(0.5 * (hh_ + hh_.T))
            Xs.append(X @ C_); es.append(e_); raw.append(X)
        Xe, Xo = Xs
        Lg = 4 * mu * z[:, None] * z[None] * S                       # <g_i| L_x^2 + L_y^2 |g_j>
        Wg = 2 * mu * (z[:, None] + z[None]) * S / R                 # <g_i| (2 d_x d_theta - d_z) / R |g_j>
        blk = {"R": R, "eg": es[0], "eu": es[1], "Lgg": Xe.T @ Lg @ Xe, "Luu": Xo.T @ Lg @ Xo, "Wgu": Xe.T @ Wg @ Xo}
        if mend and R - h > 0.05:
            try:
                for key, Rq in (("ap", R + h), ("am", R - h)):
                    zq, Sq, Hq = mats(Rq)
                    _, cq = geigh(raw[0].T @ Hq @ raw[0], raw[0].T @ Sq @ raw[0], subset_by_index=[0, 0])
                    gq = raw[0] @ cq[:, 0]
                    gq = gq / np.sqrt(gq @ Sq @ gq)
                    vq = Xe.T @ (pref * np.exp(-mu * (z[:, None] - zq[None]) ** 2)) @ gq
                    blk[key] = vq if vq[0] >= 0 else -vq
            except np.linalg.LinAlgError:
                blk.pop("ap", None)
        if prev is not None:
            zp, Xep, Xop = prev
            Sc = pref * np.exp(-mu * (zp[:, None] - z[None]) ** 2)
            Dg = 2 * mu * (z[None] - zp[:, None]) * Sc                # <g_i at R_k| d/dz |g_j at R_(k+1)>
            out[-1].update({"Ogg": Xep.T @ Sc @ Xe, "Ouu": Xop.T @ Sc @ Xo, "Dgu": Xep.T @ Dg @ Xo, "Dug": Xop.T @ Dg @ Xe})
        out.append(blk)
        prev = (z, Xe, Xo)
    return out


def _whole_ground(bl, h, Me, kap, ng=None, nu=None, sigma0=-0.61):
    """Lowest state of  h_el + 1/R - (1/Me) grad_R^2 - kap grad_R . grad_r  (total angular momentum
    zero, lengths already shortened for the reduced mass) on the blocks of `_whole_blocks`, with
    the first `ng` even and `nu` odd states of the light particle at each R (None: all of them).
    The radial part of grad_R is taken between neighbouring R through the overlaps of the functions
    there, so no phases or orderings have to be followed through R. Solved by inverse iteration on
    the block-tridiagonal matrix. Returns the energy, the odd states' share and the mean R."""
    from scipy.linalg import lu_factor, lu_solve
    n, eps = len(bl), 1.0 / Me
    dims = [(len(b["eg"]) if ng is None else min(ng, len(b["eg"])), len(b["eu"]) if nu is None else min(nu, len(b["eu"]))) for b in bl]
    def A(k):
        b = bl[k]; g_, u_ = dims[k]; R = b["R"]; c = 1 / R + 2 * eps / (h * h)
        Ak = np.zeros((g_ + u_, g_ + u_))
        Ak[:g_, :g_] = np.diag(b["eg"][:g_] + c) + eps * b["Lgg"][:g_, :g_] / R ** 2
        if u_:
            Ak[g_:, g_:] = np.diag(b["eu"][:u_] + c) + eps * b["Luu"][:u_, :u_] / R ** 2
            Ak[:g_, g_:] = -kap * b["Wgu"][:g_, :u_]
            Ak[g_:, :g_] = Ak[:g_, g_:].T
        return Ak
    B = []
    for k in range(n - 1):
        b = bl[k]; (g_, u_), (g2, u2) = dims[k], dims[k + 1]
        Bk = np.zeros((g_ + u_, g2 + u2))
        Bk[:g_, :g2] = -eps / (h * h) * b["Ogg"][:g_, :g2]
        if u_ and u2:
            Bk[g_:, g2:] = -eps / (h * h) * b["Ouu"][:u_, :u2]
        if u2:
            Bk[:g_, g2:] = -kap / (2 * h) * b["Dgu"][:g_, :u2]
        if u_:
            Bk[g_:, :g2] = -kap / (2 * h) * b["Dug"][:u_, :g2]
        B.append(Bk)
    def factor(sig):
        lus = []
        for k in range(n):
            Dk = A(k)
            Dk[np.diag_indices_from(Dk)] -= sig
            if k:
                Dk = Dk - B[k - 1].T @ lu_solve(lus[-1], B[k - 1])
            lus.append(lu_factor(Dk))
        return lus
    def solve(lus, b):
        y = [b[0]]
        for k in range(1, n):
            y.append(b[k] - B[k - 1].T @ lu_solve(lus[k - 1], y[k - 1]))
        x = [None] * n
        x[-1] = lu_solve(lus[-1], y[-1])
        for k in range(n - 2, -1, -1):
            x[k] = lu_solve(lus[k], y[k] - B[k] @ x[k + 1])
        return x
    def rayleigh(x):
        num = den = 0.0
        for k in range(n):
            yk = A(k) @ x[k]
            if k < n - 1:
                yk = yk + B[k] @ x[k + 1]
            if k:
                yk = yk + B[k - 1].T @ x[k - 1]
            num += float(x[k] @ yk); den += float(x[k] @ x[k])
        return num / den, np.sqrt(den)
    x = []
    for k in range(n):
        v = np.zeros(sum(dims[k])); R = bl[k]["R"]; v[0] = R * np.exp(-0.5 * (R - 2.0) ** 2); x.append(v)
    lus = factor(sigma0)
    rho = 0.0
    for it in range(200):
        x = solve(lus, x)
        new, nrm = rayleigh(x)
        x = [v / nrm for v in x]
        done = abs(new - rho) < 1e-10
        rho = new
        if done:
            break
    lus = factor(rho - 1e-4)
    for it in range(30):
        x = solve(lus, x)
        new, nrm = rayleigh(x)
        x = [v / nrm for v in x]
        done = abs(new - rho) < 2e-14
        rho = new
        if done:
            break
    odd = float(sum(float(v[dims[k][0]:] @ v[dims[k][0]:]) for k, v in enumerate(x)))
    mean_r = float(sum(bl[k]["R"] * float(v @ v) for k, v in enumerate(x)))
    return rho, odd, mean_r


def _whole_run(rows, h, n, r_lo, cut=1e-12):
    """H151: the rows of ions on one grid and on the grid of half the step; returns for each
    (ion, set of states) the energy at step zero, at the two steps, the odd share and the mean R."""
    out = {}
    for hh, nn in ((h, n), (h / 2, 2 * n + 1)):
        bl = _whole_blocks(hh, nn, r_lo, cut)
        k2 = int(np.argmin([abs(b["R"] - 2.0) for b in bl]))
        print(f"step {hh}: {nn} points from R = {bl[0]['R']:.3f} to {bl[-1]['R']:.3f}; at R = {bl[k2]['R']:.3f} the lowest even state {bl[k2]['eg'][0] + 1 / bl[k2]['R']:+.8f}, the lowest odd {bl[k2]['eu'][0] + 1 / bl[k2]['R']:+.8f}; states kept there {len(bl[k2]['eg'])} even, {len(bl[k2]['eu'])} odd (fewest anywhere {min(len(b['eg']) for b in bl)}, {min(len(b['eu']) for b in bl)})", flush=True)
        for name, M1, M2, spaces in rows:
            M = 2 * M1 * M2 / (M1 + M2)
            sc, Me = 1 / (1 + 0.5 / M), M + 0.5
            kap = sc * (1 / M1 - 1 / M2) / 2
            for label, ng, nu, kk in spaces:
                e, odd, mr = _whole_ground(bl, hh, Me, kap * kk, ng, nu)
                out.setdefault((name, label), []).append((sc * e, odd, mr))
                print(f"   {name} {label}: {sc * e:+.12f}   odd share {odd:.3e}   mean R {mr:.4f}", flush=True)
        del bl
    return {key: ((4 * v[1][0] - v[0][0]) / 3, v[0][0], v[1][0], v[1][1], v[1][2]) for key, v in out.items()}


def mass_ladder():
    """H152: does what is over in the chain go as 1 / M? H149 saw it in three ions, through a
    reading; H151 measured it in the same three without the reading (2.23, 2.15, 2.22 over
    M + m/2) and gave a reason (far apart the chain's splitting of the two atoms is too large by
    F = (1 + m/M_1)(1 + m/M_2) / (1 + m/2M)^2). Three ions with masses between 12 and 22 cannot
    tell a power of the mass. Here the masses are made up: proton and deuteron with the muon,
    both nuclei 2, 4 and 8 times heavier, and proton with triton and deuteron with triton 4 times
    heavier; the chain (two curves together with the odd curve's own term, the other odd states
    by second order) against the whole problem solved at once. Foretold before the run: in all
    of them (chain / direct - 1)(M + m/2) lies between 2.0 and 2.4, and chain / direct agrees
    with F^2 within 0.012 divided by the factor the masses were raised by.
    Second part, after the first (the product held: 2.21 to 2.39; the agreement with F^2 did not
    tighten as foretold, a part of what is over falling more slowly than 1 / M): the excess in
    pieces, by the same solver with fewer states. Through the other even states: (all even states
    with the lowest odd) less (two curves). Through the other odd states: (all odd with the
    lowest even) less (two curves), less the chain's second order for them. Foretold: the first,
    over the two curves' effect and times M + m/2, is the same at every rung, between 1.2 and 1.4
    (a pure 1 / M); the second, so scaled, rises up the ladder (from 0.67 to between 0.75 and
    1.0 at 8 times the mass): that is where the slower part sits, the nuclei's energy in the
    denominators of the other odd states, which goes as the vibration's energy and not as 1 / M.
    (The second of these follows from the first part's totals if the first holds; what is
    tested is the first.)"""
    adiabatic_coefficient(third=True, lag=True, whole=True, far=12.0, unlike=True, cut=1e-12, high=True)


def whole_other_settings():
    """H151, second part: the settings the direct solution rests on (H142's lesson), for H2+, HD+,
    pp-mu and pd-mu. Varied: the pair of steps the limit of step zero is taken from (twice as
    coarse), the outer end of the grid (R = 12 for 16; for the electron's ions 5 for 6 and the
    inner end 0.6 for 0.4), and the limit for linear dependence (1e-11 and 1e-13 for 1e-12; it is
    applied here to the even and the odd combinations apart, which is not quite the chain's way).
    Foretold before the run: the coarser pair of steps moves the energies by less than 0.3
    micro-units and the unlike effects by less than 0.05 (muonic) and 0.0002 (HD+); the ends of
    the grid move nothing by more than 0.01 (muonic) and 0.0002 (HD+); the limit moves the
    energies by less than 0.2 and the unlike effects by less than 0.1 (muonic) and 0.0002 (HD+).
    Added after the first run, in which the shorter grid moved pp-mu by 1.0 micro-unit (refuting
    what we foretold: the loosely bound state's tail is long, its weight beyond R = 12 some 1e-5):
    a grid to R = 20. Foretold: it moves pp-mu by less than 0.02, pd-mu by less than 0.01 and the
    unlike effect by less than 0.005 from the grid to R = 16 (the tail falling as
    exp(-1.34 R))."""
    like_sp = (("all even states", None, 0, 0.0),)
    unl_sp = like_sp + (("all states", None, None, 1.0),)
    MP_, MD_ = 1836.15267261, 3670.4829652
    mu_ = tb.M_MU
    el_rows = (("H2+", MP_, MP_, like_sp), ("HD+", MP_, MD_, unl_sp))
    mu_rows = (("ppμ", tb.M_P / mu_, tb.M_P / mu_, like_sp), ("pdμ", tb.M_P / mu_, tb.M_D / mu_, unl_sp))
    pub = {"H2+": -0.59713906307939, "HD+": -0.59789796860903, "ppμ": tb.SYSTEMS["ppμ"][2], "pdμ": -0.512711796501514}
    print("H151, second part: other settings (published less computed, and the unlike effect, micro-units)")
    table = []
    for label, kw_el, kw_mu in (("as in the first part", dict(h=0.01, n=559, r_lo=0.4), dict(h=0.02, n=799, r_lo=0.0)),
                                ("steps twice as coarse", dict(h=0.02, n=279, r_lo=0.4), dict(h=0.04, n=399, r_lo=0.0)),
                                ("shorter grid", dict(h=0.01, n=439, r_lo=0.6), dict(h=0.02, n=599, r_lo=0.0)),
                                ("longer grid (muonic ions to R = 20)", dict(h=0.01, n=559, r_lo=0.4), dict(h=0.02, n=999, r_lo=0.0)),
                                ("limit 1e-11", dict(h=0.01, n=559, r_lo=0.4, cut=1e-11), dict(h=0.02, n=799, r_lo=0.0, cut=1e-11)),
                                ("limit 1e-13", dict(h=0.01, n=559, r_lo=0.4, cut=1e-13), dict(h=0.02, n=799, r_lo=0.0, cut=1e-13))):
        el = _whole_run(el_rows, **kw_el)
        mu = _whole_run(mu_rows, **kw_mu)
        row = (label, 1e6 * (pub["H2+"] - el[("H2+", "all even states")][0]), 1e6 * (pub["HD+"] - el[("HD+", "all states")][0]),
               1e6 * (el[("HD+", "all states")][0] - el[("HD+", "all even states")][0]),
               1e6 * (pub["ppμ"] - mu[("ppμ", "all even states")][0]), 1e6 * (pub["pdμ"] - mu[("pdμ", "all states")][0]),
               1e6 * (mu[("pdμ", "all states")][0] - mu[("pdμ", "all even states")][0]))
        table.append(row)
        print(f"RESULT {label}: H2+ {row[1]:+.4f}   HD+ {row[2]:+.4f}   HD+ unlike effect {row[3]:+.5f}   ppμ {row[4]:+.3f}   pdμ {row[5]:+.3f}   pdμ unlike effect {row[6]:+.3f}", flush=True)
    return table


def whole_at_once():
    """H151: the whole problem solved at once in the same Gaussians, as a referee for the chain.
    After H149 the unlike effect in pd-mu, pt-mu, dt-mu by the chain (two curves together, the
    other odd states by second order) is 18, 15 and 10 % too large; what is over goes as 1 / M, and
    we set down as the next test the terms with the unlike coupling twice and the like terms once
    (kappa^2 / M). Thinking it over first gave a reason for them, which is the claim here. Far
    apart the cloud sits on one nucleus and the two atoms' energies differ by
        (1/2) [ 1 / (1 + m/M_2) - 1 / (1 + m/M_1) ] = kappa / ((1 + m/M_1) (1 + m/M_2)),
    while our count, the unlike coupling to first order between the two curves, gives
    kappa / (1 + m/2M)^2 there (M = 2 mu): too large by F = (1 + m/M_1)(1 + m/M_2) / (1 + m/2M)^2,
    about 1 + m/M. The missing factor comes from the like terms changing the cloud before the
    unlike coupling acts on it (one like term, one unlike: kappa / M in the coupling, kappa^2 / M
    in the effect). If the same holds where the bond is, the chain's unlike effect is too large by
    F^2: 1.171, 1.150, 1.095 for pd-mu, pt-mu, dt-mu, where we found 1.179, 1.154, 1.102 (against
    a "true effect" that leaned on a reading).
    The test does not lean on that reading. The whole three-body problem (no series in m/M or in
    kappa) is solved in the chain's own Gaussians: at every R of a grid the light particle may be
    in any state the Gaussians hold, even or odd; the nuclei's kinetic energy is taken between
    neighbouring R through the overlaps of the functions there (so nothing has to be followed
    through R), the turning of the axis through <L^2> / R^2, and the unlike term
    -kappa grad_R . grad_r in full. Two steps in R and the limit of step zero from them. The same
    solver with fewer states of the light particle gives the chain's own pieces: the lowest even
    state alone (the curve with its first-order term), the lowest even and lowest odd (the two
    curves together), all odd states with the lowest even one, all even states with the lowest
    odd one.
    Predictions, written before the run (micro-units of the light particle's own unit):
      (a) check on the electron's ions: for H2+ and D2+ (v = 0) published less computed is between
          -1.0 and -0.6 (our curve's own error; the T2+ line is -0.79 at its lowest level); for HD+
          likewise, and the effect of the nuclei being unlike, HD+ against like nuclei of mass
          2 mu, is -0.0767 within 0.002;
      (b) pp-mu, dd-mu, tt-mu: published less computed between -4 and 0, where the chain is left
          with +127, +21, +6: what the chain is left with is the series cut short, not the
          Gaussians;
      (c) pd-mu, pt-mu, dt-mu: published less computed between -4 and 0;
      (d) so the effect of unlike nuclei, computed directly, is -1221, -2200, -144 within 8 (the
          reading of the like remainder was right within 8);
      (e) the lowest even and lowest odd state alone give what the chain's two curves gave,
          -1227.6, -2155.7, -133.8, within 3, 3 and 0.5;
      (f) the chain's whole unlike effect (-1443.9, -2544.0, -158.9) over the direct one is F^2
          (1.171, 1.150, 1.095) within 0.015;
      (g) a supposition more than a prediction: far apart the missing factor comes half from the
          even side (the lowest even state changed by the like terms) and half from the odd; so
          all even states with the lowest odd one give an effect smaller in size than the two
          curves' by 70 to 150 (pd-mu), and the pieces add: full = (all odd) + (all even) - (two
          curves) within 15."""
    run = _whole_run
    like_sp = (("lowest even state alone", 1, 0, 0.0), ("all even states", None, 0, 0.0))
    unl_sp = like_sp + (("two curves", 1, 1, 1.0), ("all odd, lowest even", 1, None, 1.0), ("all even, lowest odd", None, 1, 1.0), ("all states", None, None, 1.0))
    MP_, MD_ = 1836.15267261, 3670.4829652
    mu_ = tb.M_MU
    print("H151, the whole problem solved at once in the chain's Gaussians")
    print("the electron's ions (the check):")
    el = run((("H2+", MP_, MP_, like_sp), ("D2+", MD_, MD_, like_sp), ("HD+", MP_, MD_, unl_sp)), 0.01, 559, 0.4)
    pub_el = {"H2+": -0.59713906307939, "D2+": -0.59878878430446, "HD+": -0.59789796860903}
    print("ion   published   computed, all states (step zero)   published less computed   the same at the coarser and the finer step   the series beyond first order (all even states less the lowest alone)")
    for name in ("H2+", "D2+", "HD+"):
        full = el[(name, "all states")] if name == "HD+" else el[(name, "all even states")]
        print(f"{name}   {pub_el[name]:+.12f}   {full[0]:+.12f}   {1e6 * (pub_el[name] - full[0]):+.4f}   {1e6 * (pub_el[name] - full[1]):+.4f}, {1e6 * (pub_el[name] - full[2]):+.4f}   {1e6 * (el[(name, 'all even states')][0] - el[(name, 'lowest even state alone')][0]):+.4f}")
    hd = {lab: 1e6 * (el[("HD+", lab)][0] - el[("HD+", ref)][0]) for lab, ref in (("two curves", "lowest even state alone"), ("all odd, lowest even", "lowest even state alone"), ("all even, lowest odd", "all even states"), ("all states", "all even states"))}
    print(f"HD+, the effect of the nuclei being unlike: two curves {hd['two curves']:+.5f} (the chain: -0.0690), all odd states with the lowest even {hd['all odd, lowest even']:+.5f} (the chain: -0.0767), all even with the lowest odd {hd['all even, lowest odd']:+.5f}, all states {hd['all states']:+.5f}", flush=True)
    print("the muonic ions:")
    rows = (("ppμ", tb.M_P / mu_, tb.M_P / mu_, like_sp), ("ddμ", tb.M_D / mu_, tb.M_D / mu_, like_sp), ("ttμ", tb.M_T / mu_, tb.M_T / mu_, like_sp),
            ("pdμ", tb.M_P / mu_, tb.M_D / mu_, unl_sp), ("ptμ", tb.M_P / mu_, tb.M_T / mu_, unl_sp), ("dtμ", tb.M_D / mu_, tb.M_T / mu_, unl_sp))
    mu = run(rows, 0.02, 799, 0.0)
    pub = {"ppμ": tb.SYSTEMS["ppμ"][2], "ddμ": tb.SYSTEMS["ddμ"][2], "ttμ": tb.SYSTEMS["ttμ"][2],
           "pdμ": -0.512711796501514, "ptμ": -0.519880089782920, "dtμ": -0.538594975061413}      # Frolov and Wardlaw (arXiv:1008.3010), tables 1 and 3
    chain_like = {"ppμ": -0.4945142685, "ddμ": -0.5311321591, "ttμ": -0.5463805490, "pdμ": -0.5115507082, "ptμ": -0.5177248239, "dtμ": -0.5384632989}   # the chain for like nuclei (of mass 2 mu), H142, H147
    chain_two = {"pdμ": -1227.59, "ptμ": -2155.72, "dtμ": -133.78}                                 # H147
    chain_whole = {"pdμ": -1443.86, "ptμ": -2544.02, "dtμ": -158.89}                               # H147 (with H149's moving correction: -1440.57, -2538.28, -158.56)
    true_read = {"pdμ": -1221.4, "ptμ": -2199.7, "dtμ": -143.9}                                    # H145, with the like remainder read between three ions
    print("ion   published   computed, all states (step zero)   published less computed   the same at the coarser and the finer step   the chain for like nuclei of this mass (2 mu) less the direct like solution   odd share   mean R")
    for name, M1, M2, _ in rows:
        full = mu[(name, "all states")] if (name, "all states") in mu else mu[(name, "all even states")]
        print(f"{name}   {pub[name]:+.12f}   {full[0]:+.12f}   {1e6 * (pub[name] - full[0]):+.3f}   {1e6 * (pub[name] - full[1]):+.3f}, {1e6 * (pub[name] - full[2]):+.3f}   {1e6 * (chain_like[name] - mu[(name, 'all even states')][0]):+.3f}   {full[3]:.5f}   {full[4]:.4f}")
    print("the effect of the nuclei being unlike (micro-units):")
    print("ion   two curves (direct)   the chain's two curves   all odd states with the lowest even   all even states with the lowest odd   all states: the direct effect   the pieces added (all odd + all even - two curves)   the true effect as read in H145   the chain's whole (H147)   chain over direct   F^2 far apart   (chain / direct - 1) (M + m/2)")
    res = {}
    for name, M1, M2, _ in rows[3:]:
        M = 2 * M1 * M2 / (M1 + M2)
        e = {lab: 1e6 * (mu[(name, lab)][0] - mu[(name, ref)][0]) for lab, ref in (("two curves", "lowest even state alone"), ("all odd, lowest even", "lowest even state alone"), ("all even, lowest odd", "all even states"), ("all states", "all even states"))}
        F2 = ((1 + 1 / M1) * (1 + 1 / M2) / (1 + 0.5 / M) ** 2) ** 2
        ratio = chain_whole[name] / e["all states"]
        res[name] = (e, F2, ratio)
        print(f"{name}   {e['two curves']:+.2f}   {chain_two[name]:+.2f}   {e['all odd, lowest even']:+.2f}   {e['all even, lowest odd']:+.2f}   {e['all states']:+.2f}   {e['all odd, lowest even'] + e['all even, lowest odd'] - e['two curves']:+.2f}   {true_read[name]:+.1f}   {chain_whole[name]:+.2f}   {ratio:.4f}   {F2:.4f}   {(ratio - 1) * (M + 0.5):.3f}", flush=True)
    return el, mu, res


def _whole_series(bl, h, Me):
    """H153: the direct solution for like nuclei taken apart. P is the lowest even state of the light
    particle at every R, Q all the other even states. With chi, E0 the lowest state in P alone (the
    curve with its first-order term), w = H_QP chi is what couples it to Q, and to second order in
    that coupling the energy is E2 = -w . (H_QQ - E0)^-1 w. Writing H_QQ - E0 = gap + K, with gap(R)
    the other states' energies above the lowest at the same R and K the rest (K_U = U_0(R) - E0,
    K_R the nuclei's radial kinetic energy in Q through the overlaps between neighbouring R, K_L the
    other states' own turning with the axis, <L^2> / (Me R^2)), the series in K is
    E2 = T0 + T1 + ..., T_j = -w . (-G K)^j G w, G = 1 / gap. Odd orders in the coupling vanish; the
    fourth is E4 = -sum_v <chi_v| H_PQ y>^2 / (E_v - E0) - E2 (y . y), y = (H_QQ - E0)^-1 w.
    E2, E4 and the rest are taken with w exactly as the grid has it. For the parts (the lag, with
    chi'; standing, with chi; mixed) w is formed anew from the blocks' mended neighbours ("ap",
    "am": the lowest state at R + h and R - h in the same combinations of Gaussians as at R), since
    a second difference across a change in the count of functions kept is not to be trusted (H142,
    and the first run of this test). All energies before the shortening for the reduced mass."""
    from scipy.linalg import eigh_tridiagonal, lu_factor, lu_solve
    n, eps = len(bl), 1.0 / Me
    R = np.array([b["R"] for b in bl])
    sg = np.ones(n)
    for k in range(n - 1):                                            # the lowest state's sign followed through R
        sg[k + 1] = sg[k] * (1.0 if bl[k]["Ogg"][0, 0] >= 0 else -1.0)
    e0 = np.array([b["eg"][0] for b in bl])
    dg = e0 + 1 / R + 2 * eps / (h * h) + eps * np.array([b["Lgg"][0, 0] for b in bl]) / R ** 2
    off = -eps / (h * h) * np.array([abs(bl[k]["Ogg"][0, 0]) for k in range(n - 1)])
    Ev, Xv = eigh_tridiagonal(dg, off)
    E0, chi = Ev[0], Xv[:, 0] * np.sign(Xv[int(np.argmax(np.abs(Xv[:, 0]))), 0])
    zero = lambda k: np.zeros(len(bl[k]["eg"]) - 1)
    cp, cm = np.append(chi[1:], 0.0), np.append(0.0, chi[:-1])
    a = [sg[k + 1] * bl[k]["Ogg"][1:, 0] if k < n - 1 else zero(k) for k in range(n)]      # <n at R_k | 0 at R_k+1>
    b_ = [sg[k - 1] * bl[k - 1]["Ogg"][0, 1:] if k else zero(k) for k in range(n)]        # <0 at R_k-1 | n at R_k>
    wL = [eps * sg[k] * bl[k]["Lgg"][1:, 0] / R[k] ** 2 * chi[k] for k in range(n)]
    w_grid = [wL[k] - eps / (h * h) * (a[k] * cp[k] + b_[k] * cm[k]) for k in range(n)]
    wl, ws, mended = [], [], 0
    for k in range(n):
        if "ap" in bl[k] and "am" in bl[k]:
            ak, bk = sg[k] * bl[k]["ap"][1:], sg[k] * bl[k]["am"][1:]
            wl.append(-eps / (h * h) * 0.5 * (ak - bk) * (cp[k] - cm[k]))
            ws.append(wL[k] - eps / (h * h) * (ak + bk) * chi[k])
            mended += 1
        else:
            wl.append(-eps / (h * h) * 0.5 * (a[k] - b_[k]) * (cp[k] - cm[k]))
            ws.append(wL[k] - eps / (h * h) * 0.5 * (a[k] + b_[k]) * (cp[k] + cm[k]))
    gap = [b["eg"][1:] - b["eg"][0] for b in bl]
    dot = lambda x, y: float(sum(float(u @ v) for u, v in zip(x, y)))
    add = lambda *xs: [sum(v) for v in zip(*xs)]
    G = lambda x: [x[k] / gap[k] for k in range(n)]
    KU = lambda x: [(e0[k] + 1 / R[k] - E0) * x[k] for k in range(n)]
    KL = lambda x: [eps / R[k] ** 2 * (bl[k]["Lgg"][1:, 1:] @ x[k]) for k in range(n)]
    def KR(x):
        out = []
        for k in range(n):
            y = 2 * x[k]
            if k < n - 1:
                y = y - bl[k]["Ogg"][1:, 1:] @ x[k + 1]
            if k:
                y = y - bl[k - 1]["Ogg"][1:, 1:].T @ x[k - 1]
            out.append(eps / (h * h) * y)
        return out
    w = add(wl, ws)
    xl, xs = G(wl), G(ws)
    res = {"E0": E0, "points mended": float(mended), "lag": -dot(wl, xl), "standing": -dot(ws, xs), "mixed": -2 * dot(wl, xs)}
    res["gap-only, the grid's own coupling"] = -dot(w_grid, G(w_grid))
    for nm, Kp in (("U", KU), ("R", KR), ("L", KL)):
        kl, ks = Kp(xl), Kp(xs)
        res["T1 " + nm + " lag"], res["T1 " + nm + " standing"], res["T1 " + nm + " mixed"] = dot(xl, kl), dot(xs, ks), 2 * dot(xs, kl)
    x = add(xl, xs)
    for j in range(3):                                                # the series in K, with the mended coupling
        res[f"T{j}"] = -dot(w, x)
        x = [-v for v in G(add(KU(x), KL(x), KR(x)))]
    def block_solve(D, Bu, rhs):
        lus = []
        for k in range(n):
            Dk = D(k)
            if k and Bu:
                Dk = Dk - Bu[k - 1].T @ lu_solve(lus[-1], Bu[k - 1])
            lus.append(lu_factor(Dk))
        outs = []
        for b in rhs:
            y = [b[0]]
            for k in range(1, n):
                y.append(b[k] - Bu[k - 1].T @ lu_solve(lus[k - 1], y[k - 1]) if Bu else b[k])
            x_ = [None] * n
            x_[-1] = lu_solve(lus[-1], y[-1])
            for k in range(n - 2, -1, -1):
                x_[k] = lu_solve(lus[k], y[k] - Bu[k] @ x_[k + 1] if Bu else y[k])
            outs.append(x_)
        return outs
    Bq = [-eps / (h * h) * bl[k]["Ogg"][1:, 1:] for k in range(n - 1)]
    Lq = lambda k: eps * bl[k]["Lgg"][1:, 1:] / R[k] ** 2
    Dfull = lambda k: np.diag(bl[k]["eg"][1:] + 1 / R[k] + 2 * eps / (h * h) - E0) + Lq(k)
    yl, ys, y = block_solve(Dfull, Bq, (wl, ws, w_grid))
    E2 = -dot(w_grid, y)
    res.update({"E2": E2, "E2 lag": -dot(wl, yl), "E2 standing": -dot(ws, ys), "E2 mixed": -2 * dot(wl, ys)})
    zl, zs = block_solve(lambda k: Dfull(k) - Lq(k), Bq, (wl, ws))                         # the other states' turning left out of the denominators
    res.update({"noL lag": -dot(wl, zl), "noL standing": -dot(ws, zs), "noL mixed": -2 * dot(wl, zs)})
    ql, qs = block_solve(lambda k: np.diag(gap[k]) + Lq(k), None, (wl, ws))                # gap and turning alone
    res.update({"gapL lag": -dot(wl, ql), "gapL standing": -dot(ws, qs), "gapL mixed": -2 * dot(wl, qs)})
    u = np.zeros(n)
    for k in range(n):
        t = eps * bl[k]["Lgg"][0, 1:] @ y[k] / R[k] ** 2
        if k < n - 1:
            t -= eps / (h * h) * (bl[k]["Ogg"][0, 1:] @ y[k + 1])
        if k:
            t -= eps / (h * h) * (bl[k - 1]["Ogg"][1:, 0] @ y[k - 1])
        u[k] = -sg[k] * t
    res["check: chi . H_PQ psi_1 less E2"] = float(chi @ u) - E2
    cv = Xv[:, 1:].T @ u
    res["E4 reshaping"] = -float(np.sum(cv ** 2 / (Ev[1:] - E0)))
    res["E4 norm"] = -E2 * dot(y, y)
    res["weight in Q"] = dot(y, y)
    full = _whole_ground(bl, h, Me, 0.0, None, 0)[0]
    res["full"] = full
    res["sixth order and on"] = full - E0 - E2 - res["E4 reshaping"] - res["E4 norm"]
    return res


def like_remainders_other_settings():
    """H153, second part: the settings the taking apart rests on. Steps twice as coarse, and the
    limit for linear dependence 1e-11 and 1e-13 for 1e-12 (it moves the R at which the count of
    functions kept changes). Foretold before this run (the first part seen): the whole second order
    by parts, the turning with everything else in place and the fourth order move by less than 0.5
    (pp-mu), 0.2 (dd-mu), 0.1 (tt-mu); the gap-only parts and K's first terms by less than 1, 0.3,
    0.15."""
    return like_remainders((("steps twice as coarse", 0.04, 399, 1e-12), ("limit 1e-11", 0.02, 799, 1e-11), ("limit 1e-13", 0.02, 799, 1e-13)))


def like_remainders(settings=(("as in H151", 0.02, 799, 1e-12),)):
    """H153: which terms make up what the chain is left with for like nuclei? For pp-mu, dd-mu,
    tt-mu the chain (curve, first-order term, then to second order the lag, the standing and the
    mixed part with only the gap in the denominators, and the lag's denominators' first correction)
    is lower than the direct solution of H151 by 131.4, 23.3, 8.1 micro-units; of that 4.2, 1.5, 0.8
    is in the first-order stage (the two programs' lowest state alone), so 127.2, 21.8, 7.4 is in
    what comes after. Seen in H151's numbers before this test was thought out (so a pattern after
    the fact): that remainder over the direct solution's part beyond first order (2149.6, 723.6,
    380.2) is 0.59 / (M + m/2) for all three (0.555, 0.551, 0.526 with the first-order stage taken
    out): relatively one order in m/M further on.
    The claim. In the exact second-order energy the denominator is the gap plus K, the nuclei's own
    energy while the cloud is in the other state. The chain has K to first order for the lag only,
    with the cloud's other states frozen (H136). It lacks the other states' own first-order term
    (their own turning with the axis, <L^2> / (Me R^2), and parting): they are p- and d-like along
    the axis, <L^2> of 2 to 6, so with R near 3 and gaps near 0.6 the denominators are larger by
    about (0.3 to 0.7) / Me. That is of the size and of the mass dependence seen.
    The test: the direct solution taken apart (`_whole_series`), every piece from the same blocks,
    two steps and the limit of step zero. Predictions, written before the run (micro-units):
      (a) the gap-only second order agrees with the chain's: lag -1034.90, -430.48, -248.56;
          standing -1087.63, -275.97, -122.85; mixed -295.92, -82.27, -37.18; each within 0.5 %;
      (b) K's first term for the lag without the turning (K_U + K_R) is the chain's denominators'
          correction, +141.71, +43.32, +21.01, within 15 % (the chain froze the other states);
      (c) the other states' turning in the denominators (K_L, first term, all three parts) is the
          main piece: between half and one and a half times 127.2, 21.8, 7.4;
      (d) K_U + K_R to first order for the standing and mixed parts together is smaller in size
          than half of (c) (K_U + the vibration's kinetic energy give zero on chi itself);
      (e) all the rest together (K to second order and on, fourth order in the coupling and on) is
          smaller in size than a third of 127.2, 21.8, 7.4;
      (f) (c) over the gap-only second order, times M + m/2, is the same for the three ions within
          15 %;
      (g) the fourth order is smaller in size than 20, 3, 1.5 and what is beyond it smaller than 1.
    After the first run (a fault of ours in the taking apart, not in the solution). The whole second
    order, the fourth and the rest came out sound (they add up to the direct solution to 1e-9), but
    the gap-only standing part came 15 % larger than the chain's (-1251 for -1088, pp-mu), changed
    by 4 % when the step was halved, and K's first term for it was 290000 micro-units and grew
    thirtyfold with the halving. At R = 2 and R = 3 alone the same blocks give the chain's a, c2, b
    to the fourth decimal at every step from 0.04 to 0.001. So the trouble is at the R where the
    count of Gaussians kept changes: there the second difference of the lowest state between
    neighbouring R is taken across the change, H142's fault again, now in our taking apart (the
    direct solution itself does not take that difference: it only uses the overlaps). Mended as in
    H142: for the parts, the lowest state at R + h and R - h is found in the same combinations of
    Gaussians as at R. The predictions stand as written; (a) to (f) are judged on the mended run,
    (g) was settled by the first run already (the fourth order and what is beyond do not hang on
    the mend). In the rewriting for the mend we put a wrong sign into the fourth order's reshaping
    part; the check printed with it (chi . H_PQ psi_1 less E2, zero when right) showed 320 and the
    sign was put back before any number was used."""
    mu_ = tb.M_MU
    ions = (("ppμ", tb.M_P / mu_), ("ddμ", tb.M_D / mu_), ("ttμ", tb.M_T / mu_))
    chain = {"ppμ": (-0.4922374827, -1034.90, -1087.63, -295.92, 141.71, -0.4945142685), "ddμ": (-0.5303867733, -430.48, -275.97, -82.27, 43.32, -0.5311321591),
             "ttμ": (-0.5459929680, -248.56, -122.85, -37.18, 21.01, -0.5463805490)}     # the chain at far = 12, limit 1e-12 (H150's run): first order, lag, standing, mixed, denominators, whole
    parts = ("lag", "standing", "mixed")
    print("H153, what the chain is left with for like nuclei: the direct solution taken apart (micro-units)")
    table = {}
    for label, h, n, cut in settings:
        got = {}
        for hh, nn in ((h, n), (h / 2, 2 * n + 1)):
            bl = _whole_blocks(hh, nn, 0.0, cut, mend=True)
            changes = sum(1 for k in range(1, nn) if len(bl[k]["eg"]) != len(bl[k - 1]["eg"]))
            for name, M in ions:
                got.setdefault(name, []).append(_whole_series(bl, hh, M + 0.5))
            del bl
        print(f"settings: {label} (steps {h} and {h / 2}, {n} and {2 * n + 1} points, limit {cut:g}; the count of even functions kept changes {changes} times along the finer grid)")
        for name, M in ions:
            sc, Me = 1 / (1 + 0.5 / M), M + 0.5
            c_, f_ = got[name]
            z = {k: sc * (4 * f_[k] - c_[k]) / 3 for k in c_}
            m = {k: 1e6 * v for k, v in z.items()}
            st = lambda k: f"[{1e6 * sc * c_[k]:+.3f}, {1e6 * sc * f_[k]:+.3f}]"
            ch = chain[name]
            beyond = m["full"] - m["E0"]
            rem_all = 1e6 * (ch[5] - z["full"])
            rem1 = 1e6 * (ch[0] - z["E0"])
            rem2 = rem1 - rem_all                                      # what the chain lacks after the first-order stage (positive)
            t0 = sum(m[p_] for p_ in parts)
            t1L = sum(m[f"T1 L {p_}"] for p_ in parts)
            t1UR_sm = sum(m[f"T1 {q} {p_}"] for q in "UR" for p_ in ("standing", "mixed"))
            t1UR_lag = m["T1 U lag"] + m["T1 R lag"]
            e2p = sum(m[f"E2 {p_}"] for p_ in parts)
            e4 = m["E4 reshaping"] + m["E4 norm"]
            chl, chs, chm = ch[1] + ch[4], ch[2], ch[3]
            print(f"{name}   M + m/2 = {Me:.4f}   lowest state alone {z['E0']:+.12f} (the chain {ch[0]:+.10f}: {rem1:+.3f})   all even states {z['full']:+.12f}   beyond first order {beyond:+.3f}   the chain less the direct solution {rem_all:+.3f}, after the first-order stage {-rem2:+.3f}   points mended {int(c_['points mended'])} of {n}, {int(f_['points mended'])} of {2 * n + 1}")
            print(f"   gap-only second order: lag {m['lag']:+.3f} {st('lag')} (chain {ch[1]:+.2f})   standing {m['standing']:+.3f} {st('standing')} (chain {ch[2]:+.2f})   mixed {m['mixed']:+.3f} {st('mixed')} (chain {ch[3]:+.2f})   together {t0:+.3f}   with the grid's own coupling instead {m['gap-only, the grid\'s own coupling']:+.3f} {st('gap-only, the grid\'s own coupling')}")
            print("   K to first order      " + "   ".join(f"{p_}: U {m[f'T1 U {p_}']:+.3f}, R {m[f'T1 R {p_}']:+.3f} {st(f'T1 R {p_}')}, turning {m[f'T1 L {p_}']:+.3f}" for p_ in parts))
            print(f"   the lag's U + R {t1UR_lag:+.3f} (the chain's denominators' correction {ch[4]:+.2f})   the turning, all parts {t1L:+.3f}   U + R for standing and mixed {t1UR_sm:+.3f}")
            print("   the series in K (mended coupling): " + ", ".join(f"T{j} {m[f'T{j}']:+.3f} {st(f'T{j}')}" for j in range(3)) + f" (T2 changes with the step: K applied twice crosses the changes of count again, so it is not to be trusted)   K beyond its first term, from the whole: {e2p - m['T0'] - m['T1']:+.3f}")
            print(f"   whole denominators: the second order with the grid's own coupling {m['E2']:+.3f} {st('E2')}; by parts lag {m['E2 lag']:+.3f} {st('E2 lag')}, standing {m['E2 standing']:+.3f} {st('E2 standing')}, mixed {m['E2 mixed']:+.3f} {st('E2 mixed')}, together {e2p:+.3f}")
            print(f"   against the chain: lag with its correction {chl:+.2f}: direct less chain {m['E2 lag'] - chl:+.3f}; standing {chs:+.2f}: {m['E2 standing'] - chs:+.3f}; mixed {chm:+.2f}: {m['E2 mixed'] - chm:+.3f}")
            print("   the other states' turning in the denominators, everything else in place: " + ", ".join(f"{p_} {m[f'E2 {p_}'] - m[f'noL {p_}']:+.3f}" for p_ in parts) + f", together {e2p - sum(m[f'noL {p_}'] for p_ in parts):+.3f}; with the gap alone beside it: " + ", ".join(f"{p_} {m[f'gapL {p_}'] - m[p_]:+.3f}" for p_ in parts) + f", together {sum(m[f'gapL {p_}'] - m[p_] for p_ in parts):+.3f}")
            print("   all but the turning in the denominators, from the gap-only value: " + ", ".join(f"{p_} {m[f'noL {p_}'] - m[p_]:+.3f}" for p_ in parts) + f", together {sum(m[f'noL {p_}'] - m[p_] for p_ in parts):+.3f}")
            print(f"   fourth order: reshaping {m['E4 reshaping']:+.3f}, norm {m['E4 norm']:+.3f} (weight in the other states {z['weight in Q'] / sc:.5f}), together {e4:+.3f}   sixth order and on {m['sixth order and on']:+.3f}   check {m['check: chi . H_PQ psi_1 less E2']:+.1e}")
            acc = (m["E2 lag"] - chl) + (m["E2 standing"] - chs) + (m["E2 mixed"] - chm) + (m["E2"] - e2p) + e4 + m["sixth order and on"]
            print(f"   the account: lag {m['E2 lag'] - chl:+.3f}; standing {m['E2 standing'] - chs:+.3f}; mixed {m['E2 mixed'] - chm:+.3f}; the grid's own coupling less the mended parts {m['E2'] - e2p:+.3f}; fourth order {e4:+.3f}; beyond {m['sixth order and on']:+.3f}; sum {acc:+.3f} against {rem2:+.3f}")
            print(f"   RESULT {label} {name}: first-order turning over the remainder {t1L / rem2:.3f}; the same over the gap-only second order times M + m/2: {-t1L / t0 * Me:.4f}; turning with everything else in place over the remainder {(e2p - sum(m[f'noL {p_}'] for p_ in parts)) / rem2:.3f}; times M + m/2 over the whole second order {-(e2p - sum(m[f'noL {p_}'] for p_ in parts)) / e2p * Me:.4f}", flush=True)
            table[(label, name)] = (m, rem2, t1L, t1UR_lag, t1UR_sm, e4)
            print(f"   PIECES {label} {name}: remainder {rem2:+.3f} = first-order stage apart; gap-only parts direct less chain {t0 - (ch[1] + ch[2] + ch[3]):+.3f}; lag's first term (U + R) less the chain's correction {t1UR_lag - ch[4]:+.3f}; turning, first term {t1L:+.3f}; U + R first term for standing and mixed {t1UR_sm:+.3f}; K beyond its first term {e2p - m['T0'] - m['T1']:+.3f}; grid's coupling less mended {m['E2'] - e2p:+.3f}; fourth order {e4:+.3f}; beyond {m['sixth order and on']:+.3f}", flush=True)
    return table


def first_order_stage():
    """H154: why do the two programs differ in the first-order stage? For like nuclei the chain's
    first stage (the curve U(R) with the first-order term <-grad_R^2> / (M + m/2) added, then the
    vibration) lies 4.2, 1.5, 0.8 micro-units below the direct solution's lowest state alone
    (pp-mu, dd-mu, tt-mu; H153), in the same Gaussians. The direct solution uses the curve and the
    overlaps between neighbouring R at every 0.01 or 0.02 in R; the chain computes curve and
    bracket every 0.1 from R = 0.3 to 12 and draws a cubic spline through them, with 1/R - 2 below
    0.3 and -1/2 + c / R^4 beyond 12 (bracket 1/4 there), a vibration grid of 28000 points to
    R = 14, the limit for linear dependence applied to all the Gaussians at once (the direct
    solution: even and odd apart), and the bracket's radial part from the clouds at R - 0.01 and
    R + 0.01, each with its own count of functions kept (H142's mend was made for the lag, not
    here).
    The test swaps one thing at a time. From the direct solution's own curve and bracket at every
    0.01: (A) splined through all points, on the chain's vibration grid; (B) the same to R = 16;
    (C) sampled at the chain's points 0.1 apart with the chain's continuations; (C2) 0.05 apart;
    (C3) the curve alone 0.1 apart; (C4) the bracket alone 0.1 apart. Then the chain's stage built
    anew here in its own way (limit on all Gaussians at once, bracket from R -+ 0.01): (D) 0.1
    apart, which should give the chain's own numbers; (E) 0.05 apart; (F) as D but with the
    direct solution's bracket in place of the chain's.
    Predictions, written before the run (micro-units): the fault is on the chain's side and is the
    spline through points 0.1 apart. (1) A equals the direct solution's lowest state alone within
    0.3, and B differs from A by less than 0.1; (2) D gives the chain's -0.4922374827,
    -0.5303867733, -0.5459929680 within 0.05; (3) C less A is between -5 and -3 (pp-mu), -2 and -1
    (dd-mu), -1.1 and -0.5 (tt-mu), most of it from the curve (C3) and not the bracket (C4);
    (4) with points 0.05 apart (C2, E) what is left is below 0.5, 0.2, 0.1; (5) curve and bracket
    themselves, point by point at the chain's points, agree between the two ways within 0.05
    micro-units (curve) and 1e-4 (bracket) wherever the count does not change within 0.01.
    Added after the first run, in which the spline turned out to matter little and our rebuilt chain
    stage (D) missed the chain's printed values by 1.1, 0.5, 0.3: the two ends apart (G, H), and the
    bracket's turning part taken the chain's way, the cloud turned by the angle 0.01 (D2), where D
    had it in closed form.
    Second part, the electron's ions (H2+, D2+, T2+, levels 0 to 19): do the same things touch what
    was said of them? Foretold before that run: the turned cloud moves no level by more than 0.03
    micro-units (most at the top of the ladder, where R is large); points 0.1 apart move v = 0 by
    less than 0.05 and no level by more than 0.1; the lower end moves nothing (below 0.0001)."""
    from scipy.special import erf
    from scipy.linalg import eigh_tridiagonal
    from scipy.interpolate import CubicSpline
    mu_ = tb.M_MU
    ions = (("ppμ", tb.M_P / mu_, -0.4922374827), ("ddμ", tb.M_D / mu_, -0.5303867733), ("ttμ", tb.M_T / mu_, -0.5459929680))
    h = 0.01
    direct = {name: [] for name, _, _ in ions}
    for hh, nn in ((2 * h, 799), (h, 1599)):
        bl = _whole_blocks(hh, nn, 0.0, 1e-12)
        for name, M, _ in ions:
            direct[name].append(_whole_ground(bl, hh, M + 0.5, 0.0, 1, 0)[0] / (1 + 0.5 / M))
        if hh > h:
            del bl
    Rf = np.array([b["R"] for b in bl])
    Uf = np.array([b["eg"][0] for b in bl]) + 1 / Rf
    Of = np.array([abs(b["Ogg"][0, 0]) for b in bl[:-1]])
    Lf = np.array([b["Lgg"][0, 0] for b in bl])
    df = np.concatenate([[1 - Of[0]], (1 - Of[1:]) + (1 - Of[:-1]), [1 - Of[-1]]]) * np.array([2.0] + [1.0] * (len(Rf) - 2) + [2.0])
    Bf = Lf / Rf ** 2 + df / (h * h)                                  # the direct solution's bracket <-grad_R^2> at every point
    kept = np.array([len(b["eg"]) + len(b["eu"]) for b in bl])
    del bl
    F0 = lambda x: np.where(x < 1e-12, 1.0, 0.5 * np.sqrt(np.pi / np.maximum(x, 1e-300)) * erf(np.sqrt(np.maximum(x, 0.0))))
    big_n = 0.04 * 1.9 ** np.arange(20)
    big_x = np.array([0.06, 0.15, 0.4, 1.0, 2.5, 6.0])
    fr = [(-1.0, big_n), (1.0, big_n)] + [(f_, big_x) for f_ in (0.0, -0.25, 0.25, -0.5, 0.5, -0.75, 0.75, -1.3, 1.3, -1.6, 1.6)]
    a = np.concatenate([e_ for f_, e_ in fr])
    f = np.concatenate([np.full(len(e_), f_) for f_, e_ in fr])
    p = a[:, None] + a[None]
    mu = a[:, None] * a[None] / p
    pref = (np.pi / p) ** 1.5
    def chain_solve(R, cut=1e-12):                                    # the chain's way: the limit on all the Gaussians at once
        z = f * R / 2
        d2 = (z[:, None] - z[None]) ** 2
        S = pref * np.exp(-mu * d2)
        Pz = (a[:, None] * z[:, None] + a[None] * z[None]) / p
        Hg = mu * (3 - 2 * mu * d2) * S
        for zc in (-R / 2, R / 2):
            Hg = Hg - 2 * np.pi / p * np.exp(-mu * d2) * F0(p * (Pz - zc) ** 2)
        s_, U_ = np.linalg.eigh(S)
        keep = s_ > cut * s_.max()
        X = U_[:, keep] / np.sqrt(s_[keep])
        e_, C_ = np.linalg.eigh(X.T @ Hg @ X)
        c = X @ C_[:, 0]
        c = c / np.sqrt(c @ S @ c) * np.sign(c.sum())
        return e_[0] + 1 / R, c, z, S, int(keep.sum())
    def chain_point(R, d=0.01, th=0.01):
        E, c, z, S, nk = chain_solve(R)
        _, cm, zm, _, nm = chain_solve(R - d)
        _, cp, zp, _, np_ = chain_solve(R + d)
        radial = (1 - cm @ (pref * np.exp(-mu * (zm[:, None] - zp[None]) ** 2)) @ cp) / (2 * d * d)
        turn = c @ (4 * mu * z[:, None] * z[None] * S) @ c / R ** 2                      # <L^2> / R^2 in closed form
        rot = pref * np.exp(-mu * (z[:, None] ** 2 + z[None] ** 2 - 2 * z[:, None] * z[None] * np.cos(th)))
        turn_fd = 2 * (2 * (1 - c @ rot @ c) / th ** 2) / R ** 2                         # the chain's way: the cloud turned by the angle th
        return E, radial + turn, nk, int(nm != np_ or nm != nk), radial + turn_fd
    def curve(gu, Uv, gb, Bv, low_end=True, high_end=True):
        U_s, B_s = CubicSpline(gu, Uv), CubicSpline(gb, Bv)
        lo = 0.3 if low_end else max(gu[0], gb[0])
        hi = 12.0 if high_end else min(gu[-1], gb[-1])
        tail = (float(U_s(12.0)) + 0.5) * 12.0 ** 4
        def U(r):
            mid = U_s(np.clip(r, lo, hi))
            return np.where(r < lo, 1 / r - 2.0, np.where((r > hi) & high_end, -0.5 + tail / r ** 4, mid))
        B = lambda r: np.where((r > hi) & high_end, 0.25, B_s(np.clip(r, lo, hi)))
        return U, B
    def vib(UB, Me, sc, r_max=14.0, points=28000, weights=False, levels=None):
        U, B = UB
        hh = r_max / (points + 1)
        rr = hh * np.arange(1, points + 1)
        e, v = eigh_tridiagonal(1 / (Me / 2 * hh * hh) + U(rr) + B(rr) / Me, np.full(points - 1, -0.5 / (Me / 2 * hh * hh)), select="i", select_range=(0, (levels or 1) - 1))
        if levels:
            return sc * e
        if weights:
            w2 = v[:, 0] ** 2
            return sc * float(e[0]), float(w2[rr < 0.3].sum()), float(w2[rr > 12.0].sum()), float(np.sum(w2[rr < 0.3] * (U(rr[rr < 0.3]) - (1 / rr[rr < 0.3] - 2.0))))
        return sc * float(e[0])
    pick = lambda g: np.array([int(round(r / h)) - 1 for r in g])
    g10 = np.concatenate([np.arange(0.3, 11.95, 0.1), [12.0]])
    g05 = np.concatenate([np.arange(0.3, 11.975, 0.05), [12.0]])
    i10, i05 = pick(g10), pick(g05)
    assert np.allclose(Rf[i10], g10) and np.allclose(Rf[i05], g05)
    ch10 = np.array([chain_point(R) for R in g10])
    ch05 = np.array([chain_point(R) for R in g05])
    print("H154, the first-order stage in the two programs (energies in the light particle's unit; differences in micro-units)")
    clean = ch10[:, 3] == 0
    dU, dB, dT = 1e6 * (ch10[:, 0] - Uf[i10]), ch10[:, 1] - Bf[i10], ch10[:, 4] - ch10[:, 1]
    wU, wB = int(np.argmax(np.abs(dU))), int(np.argmax(np.abs(dB)))
    at = lambda arr, r_: arr[int(np.argmin(np.abs(g10 - r_)))]
    print(f"point by point at the chain's {len(g10)} points: the chain's curve less the direct solution's, largest {dU[wU]:+.4f} micro-units at R = {g10[wU]:.1f}")
    print(f"   the bracket (turning in closed form): largest difference {dB[wB]:+.2e} at R = {g10[wB]:.1f}; points where the count of functions kept differs among R - 0.01, R, R + 0.01: {int((~clean).sum())}" + (f" (at R = {', '.join(f'{r_:.1f}' for r_ in g10[~clean])}; largest difference there {np.abs(dB[~clean]).max():.2e})" if (~clean).any() else ""))
    print("   the bracket with the cloud turned by the angle 0.01 (the chain's way) less the closed form: at R = 1, 2, 3, 4, 6, 10: " + ", ".join(f"{at(dT, r_):+.2e}" for r_ in (1.0, 2.0, 3.0, 4.0, 6.0, 10.0)) + "; by the angle 0.02 and 0.005 at R = 2: " + ", ".join(f"{chain_point(2.0, th=t_)[4] - chain_point(2.0)[1]:+.2e}" for t_ in (0.02, 0.005)))
    print(f"   functions kept at R = 2: the chain's way {int(at(ch10[:, 2], 2.0))}, the direct solution's {int(kept[int(round(2.0 / h)) - 1])}; the curve below R = 0.3: the direct solution's less (1/R - 2) at R = 0.1, 0.2, 0.29: " + ", ".join(f"{Uf[int(round(r_ / h)) - 1] - (1 / r_ - 2.0):+.4f}" for r_ in (0.1, 0.2, 0.29)) + f" (8 R^2 / 3, from memory the united atom's rise: {8 * 0.01 / 3:.4f}, {8 * 0.04 / 3:.4f}, {8 * 0.29 ** 2 / 3:.4f})")
    cols = ("A less direct", "B: grid to 16", "G: the chain's lower end (1/R - 2 below 0.3)", "H: the chain's upper end (beyond 12)", "C0: both ends", "C: both ends and points 0.1 apart", "C2: 0.05 apart", "C3: curve alone 0.1 apart", "C4: bracket alone 0.1 apart",
            "D: the chain's way, turning in closed form", "D2: the chain's way with the turned cloud", "E2: D2 with points 0.05 apart", "D2 less the chain's printed value")
    print("ion   the direct solution's lowest state alone (step zero)   the chain's first stage (H150's run)   chain less direct   then, less A unless said:   " + "   ".join(cols) + "   weight of the vibration below R = 0.3, beyond 12   the lower end's shift by first order")
    out = {}
    m = lambda x: 1e6 * x
    for name, M, chain_e in ions:
        sc, Me = 1 / (1 + 0.5 / M), M + 0.5
        e_dir = (4 * direct[name][1] - direct[name][0]) / 3
        fine = lambda lo, hi: curve(Rf, Uf, Rf, Bf, lo, hi)
        A, w_lo, w_hi, first = vib(fine(False, False), Me, sc, weights=True)
        B_ = vib(fine(False, False), Me, sc, r_max=15.99, points=31980)
        G_, H_, C0 = vib(fine(True, False), Me, sc), vib(fine(False, True), Me, sc), vib(fine(True, True), Me, sc)
        C = vib(curve(g10, Uf[i10], g10, Bf[i10]), Me, sc)
        C2 = vib(curve(g05, Uf[i05], g05, Bf[i05]), Me, sc)
        C3 = vib(curve(g10, Uf[i10], Rf, Bf), Me, sc)
        C4 = vib(curve(Rf, Uf, g10, Bf[i10]), Me, sc)
        D = vib(curve(g10, ch10[:, 0], g10, ch10[:, 1]), Me, sc)
        D2 = vib(curve(g10, ch10[:, 0], g10, ch10[:, 4]), Me, sc)
        E2 = vib(curve(g05, ch05[:, 0], g05, ch05[:, 4]), Me, sc)
        out[name] = (e_dir, chain_e, A, B_, G_, H_, C0, C, C2, C3, C4, D, D2, E2)
        vals_ = [m(A - e_dir)] + [m(x - A) for x in (B_, G_, H_, C0, C, C2, C3, C4, D, D2, E2)] + [m(D2 - chain_e)]
        print(f"{name}   {e_dir:+.12f}   {chain_e:+.10f}   {m(chain_e - e_dir):+.3f}   " + "   ".join(f"{v:+.3f}" for v in vals_) + f"   {w_lo:.2e}, {w_hi:.2e}   {-1e6 * sc * first:+.3f}", flush=True)
        print(f"   RESULT {name}: chain less direct {m(chain_e - e_dir):+.3f} = lower end {m(G_ - A):+.3f} + upper end {m(H_ - A):+.3f} + points 0.1 apart {m(C - C0):+.3f} + the turned cloud {m(D2 - D):+.3f} + the chain's own curve and bracket values {m(D - C):+.3f} + A less direct {m(A - e_dir):+.3f} + not reproduced {m(chain_e - D2):+.3f}", flush=True)
    print("second part, the electron's ions: what the same things do to the levels (micro-units; vibration grid of 28000 points to R = 14 as in the chain)")
    print("ion   level   the turned cloud (D2 less D)   points 0.1 apart (C less C0)   0.05 apart (C2 less C0)   the chain's lower end (G less A)   all together: the chain's way less the direct solution's curve and bracket at every 0.01 (D2 less A)")
    for name, M in (("H2+", 1836.15267261), ("D2+", 3670.4829652), ("T2+", tb.M_T)):
        sc, Me = 1 / (1 + 0.5 / M), M + 0.5
        lv = {k: vib(c_, Me, sc, levels=20) for k, c_ in (("A", curve(Rf, Uf, Rf, Bf, False, False)), ("G", curve(Rf, Uf, Rf, Bf, True, False)), ("C0", curve(Rf, Uf, Rf, Bf, True, True)), ("C", curve(g10, Uf[i10], g10, Bf[i10])),
                                                           ("C2", curve(g05, Uf[i05], g05, Bf[i05])), ("D", curve(g10, ch10[:, 0], g10, ch10[:, 1])), ("D2", curve(g10, ch10[:, 0], g10, ch10[:, 4])))}
        out[name] = lv
        for v_ in (0, 1, 5, 10, 15, 19):
            print(f"{name}   v = {v_:2d}   {m(lv['D2'][v_] - lv['D'][v_]):+.4f}   {m(lv['C'][v_] - lv['C0'][v_]):+.4f}   {m(lv['C2'][v_] - lv['C0'][v_]):+.4f}   {m(lv['G'][v_] - lv['A'][v_]):+.4f}   {m(lv['D2'][v_] - lv['A'][v_]):+.4f}", flush=True)
    return out


def stiffness_from_the_grains(seeds=(155, 11), widths=(10.0, 30.0), per_width=32, nt=2 ** 13):
    """H155: the grains act back on the sound. The coupling that lets a strain lower a grain's
    hold (H120) and lets a leaning grain answer with sound (H123) also makes the block softer
    where there are grains: when the hold is lowered by e the grain leans, m_z^2 changes by
    -chi e, and by the magnetostriction the material gives way a little more. With sigma the
    stress, e = (3/2) lambda sigma / K and the grain's own strain (3/2) lambda (m_z^2 - 1/3) in a
    share f of the volume, the compliance is 1 / C times 1 + g chi, with
        g = kappa f,   kappa = ((3/2) lambda)^2 C / K
    (C the modulus; kappa is also 0.667 times (3/2) lambda over the strain where the pulses meet,
    H130): the sound's speed is c / sqrt(1 + g chi(omega)). chi differs between a grain standing
    against the steady field (not written, "up") and one standing with it (written), so the
    speed depends on what is stored; it depends on the frequency (the grain has its own
    frequency), so the pulses change shape; and the grain's friction (0.1) takes sound away.
    The whole in one scalar wave, as everywhere in H98 to H132; directions are left out.
    (a) chi(omega) of the two grains in the steady field 0.3 at 45 degrees, two ways: from the
    equation of motion made linear about rest, and from the full equation driven by a small
    short pulse (two sizes). (b) The block of H115 (98 senders, forty targets in the middle
    half, two sets): every sender's pulse at a target after its path through the block with
    grains, the senders timing for a speed they take to be right; the largest sum at the target
    over time, as a share of the sum in a block without grains. Pulses 10 and 30 of the grain's
    time units wide.
    Predictions, written before the run (by hand). (a) chi at rest: 0.19 for the grain against
    the field, 0.05 for the grain with it; own frequencies 0.74 and 1.20; with the field off
    nothing (the grain stands on its axis and m_z^2 does not answer in first order). (b) Timed
    for the block as it is with the field off (speed c), block empty (all against the field),
    field on: the sound is slower by 0.097 g, and a tenth of the sum is lost at g between 0.1
    and 0.4. (c) Timed for the empty block's speed at slow swings, block empty: what is left is
    the change of shape and the loss; a tenth lost at g between 0.3 and 1.5 for the width 10,
    and at a g at least 5 times that for the width 30. (d) Timed for the empty block, the block
    half written (every cell written or not at random; the mean taken): a tenth lost at g
    between 0.2 and 0.8; wholly written: at about half that g. (e) With one grain to a cell
    (f about 0.002, g about 0.003 for Terfenol-D with B_k = 0.1 T) every loss is under 1 %."""
    from scipy import constants as C_
    d45 = np.array([np.sin(np.pi / 4), 0.0, -np.cos(np.pi / 4)])
    alpha = 0.1
    def rhs(m, e, h0):
        h = h0 * d45 + np.array([0.0, 0.0, (1 - e) * m[2]])
        mxh = np.cross(m, h)
        return -(mxh + alpha * np.cross(m, mxh)) / (1 + alpha * alpha)
    def rest(sign, h0, e=0.0):
        m = np.array([0.05, 0.0, sign * 1.0]); m /= np.linalg.norm(m)
        for _ in range(40000):                                       # let it settle (the friction made strong)
            mxh = np.cross(m, h0 * d45 + np.array([0.0, 0.0, (1 - e) * m[2]]))
            m = m - 0.05 * np.cross(m, mxh)
            m /= np.linalg.norm(m)
        return m
    def chi_linear(m0, h0, om):
        J, d = np.zeros((3, 3)), 1e-6
        for i in range(3):
            dm = np.zeros(3); dm[i] = d
            J[:, i] = (rhs(m0 + dm, 0.0, h0) - rhs(m0 - dm, 0.0, h0)) / (2 * d)
        b = (rhs(m0, d, h0) - rhs(m0, -d, h0)) / (2 * d)
        e1 = np.cross(m0, [0.0, 1.0, 0.0]); e1 /= np.linalg.norm(e1)   # the arrow keeps its length: only the two directions across it
        E = np.stack([e1, np.cross(m0, e1)], axis=1)
        J2, b2 = E.T @ J @ E, E.T @ b
        return np.array([-2 * m0[2] * (E @ np.linalg.solve(1j * o * np.eye(2) - J2, b2))[2] for o in om])
    def chi_pulse(m0, h0, size, T=1200.0, dt=0.02):
        n = int(T / dt)
        t = dt * np.arange(n)
        ef = lambda tau: size * np.exp(-(tau - 20.0) ** 2 / (2 * 1.5 ** 2))
        m, out = m0.copy(), np.zeros(n)
        for k in range(n):
            out[k] = m[2] ** 2 - m0[2] ** 2
            tau = t[k]
            k1 = rhs(m, ef(tau), h0); k2 = rhs(m + dt / 2 * k1, ef(tau + dt / 2), h0); k3 = rhs(m + dt / 2 * k2, ef(tau + dt / 2), h0); k4 = rhs(m + dt * k3, ef(tau + dt), h0)
            m = m + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            m /= np.linalg.norm(m)
        om = 2 * np.pi * np.fft.rfftfreq(n, dt)
        keep = om < 2.0                                              # beyond, the short pulse has too little to divide by
        return om[keep], -np.fft.rfft(out)[keep] / np.fft.rfft(ef(t))[keep]
    print("(a) how much a grain's m_z^2 gives when its hold is lowered: chi(omega), steady field 0.3 at 45 degrees")
    grains = {}
    for name, sign in (("against the field (not written)", 1.0), ("with the field (written)", -1.0)):
        m0 = rest(sign, 0.3)
        ms = [rest(sign, 0.3, e_)[2] ** 2 for e_ in (-1e-4, 1e-4)]
        om_p, c1 = chi_pulse(m0, 0.3, 1e-3)
        _, c2 = chi_pulse(m0, 0.3, 2e-3)
        sel = om_p < 2.0
        cl = chi_linear(m0, 0.3, om_p[sel])
        own = om_p[sel][np.argmax(np.abs(cl))]
        peak = np.max(np.abs(cl))
        grains[name] = m0
        print(f"    {name}: m_z at rest {m0[2]:+.4f}; chi at rest, from two rests {-(ms[1] - ms[0]) / 2e-4:.4f}, linear {chi_linear(m0, 0.3, [0.0])[0].real:.4f}, pulse {c1[0].real:.4f}; own frequency (largest |chi|) {own:.3f}")
        print(f"        the two ways apart (omega below 2): {np.max(np.abs(c1[sel] - cl)):.1e} (largest |chi| {peak:.2f});  the two sizes of pulse apart: {np.max(np.abs(c1[sel] - c2[sel])):.1e}")
        print("        omega:            " + "   ".join(f"{o:7.2f}" for o in (0.0, 0.05, 0.1, 0.2, 0.3, 0.5)))
        cc = chi_linear(m0, 0.3, [0.0, 0.05, 0.1, 0.2, 0.3, 0.5])
        print("        chi, in step:     " + "   ".join(f"{v.real:7.4f}" for v in cc))
        print("        chi, lagging:     " + "   ".join(f"{-v.imag:7.4f}" for v in cc), flush=True)
    m_off = np.array([0.0, 0.0, 1.0])
    print(f"    field off: chi at rest {abs(chi_linear(m_off, 0.0, [0.0])[0]):.1e}, at omega 0.1 {abs(chi_linear(m_off, 0.0, [0.1])[0]):.1e}")
    m_up, m_dn = grains["against the field (not written)"], grains["with the field (written)"]
    # (b) the block
    g_ = np.linspace(0, 1, 5)
    S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
    w = 0.01
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    gs = 10.0 ** np.linspace(-3, 0.75, 31)
    cases = (("(b) timed for the block with the field off; empty", 0.0, None),
             ("(c) timed for the empty block (slow swings); empty", 0.0, 0.0),
             ("(d) timed for the empty block; half written", 0.5, 0.0),
             ("(d) timed for the empty block; wholly written", 1.0, 0.0),
             ("    timed for the block as it is, half written", 0.5, 0.5),
             ("    the best single speed, half written", 0.5, "best"))
    tenth = {}
    for W in widths:
        dtg = W / per_width
        t = dtg * (np.arange(nt) - nt // 2)
        om = 2 * np.pi * np.fft.fftfreq(nt, dtg)
        Sp = np.fft.fft(np.fft.ifftshift(shape(t / W)))
        aom = np.abs(om)
        use = aom < 8.0 / W                                          # beyond this the pulse has nothing (1e-12)
        cu, cd = np.zeros(nt, complex), np.zeros(nt, complex)
        cu[use] = chi_linear(m_up, 0.3, aom[use]); cd[use] = chi_linear(m_dn, 0.3, aom[use])
        neg = om < 0
        cu[neg] = np.conj(cu[neg]); cd[neg] = np.conj(cd[neg])
        cu0, cd0 = chi_linear(m_up, 0.3, [0.0])[0].real, chi_linear(m_dn, 0.3, [0.0])[0].real
        print(f"pulse width {W:g} of the grain's time units: largest sum at a target over time, share of the sum without grains (mean of the targets; weakest), two sets together")
        print("    g:                                                      " + "   ".join(f"{g:6.3f}" for g in gs[::5]) + "    a tenth lost at g")
        D = []
        for seed in seeds:
            rng = np.random.default_rng(seed)
            T = 0.25 + 0.5 * rng.random((40, 3))
            D.append(np.linalg.norm(T[:, None, :] - S[None], axis=2) / w * W)   # the paths in the grain's time units
        D = np.concatenate(D)
        def sums(g, p, pcal):
            n = np.sqrt(1 + g * ((1 - p) * cu + p * cd))
            def with_speed(nc):
                out = np.zeros(len(D))
                ph = -1j * om[use] * (n[use] - nc)
                for k in range(len(D)):                              # one target at a time
                    F = np.zeros(nt, complex)
                    F[use] = Sp[use] * np.mean(np.exp(D[k][:, None] * ph[None]), axis=0)
                    f = np.fft.ifft(F).real
                    i = int(np.argmax(f))
                    a, b, c = f[i - 1], f[i], f[(i + 1) % nt]
                    out[k] = b - (c - a) ** 2 / (8 * (a - 2 * b + c))  # the top between the points of the time grid
                return out
            if pcal is None:
                return with_speed(1.0)
            if pcal == "best":
                n0 = np.sqrt(1 + g * ((1 - p) * cu0 + p * cd0))
                best = None
                for nc in n0 + (n0 - 1) * np.linspace(-0.1, 0.4, 26):
                    r = with_speed(nc)
                    if best is None or r.mean() > best.mean():
                        best = r
                return best
            return with_speed(np.sqrt(1 + g * ((1 - pcal) * cu0 + pcal * cd0)))
        for name, p, pcal in cases:
            if pcal == "best" and W != widths[0]:
                continue
            res = np.array([[r.mean(), r.min()] for r in (sums(g, p, pcal) for g in gs)])
            below = np.flatnonzero(res[:, 0] < 0.9)
            if len(below) and below[0] > 0:
                i = below[0]
                gt = gs[i - 1] * (gs[i] / gs[i - 1]) ** ((res[i - 1, 0] - 0.9) / (res[i - 1, 0] - res[i, 0]))
            else:
                gt = float("nan")
            tenth[(name, W)] = gt
            print(f"    {name:54s}  " + "   ".join(f"{a:.3f}" for a in res[::5, 0]) + f"    {gt:.3f}")
            print(f"    {'        weakest target':54s}  " + "   ".join(f"{a:.3f}" for a in res[::5, 1]), flush=True)
        print(f"    paths from sender to target, in pulse widths: {D.min() / W:.1f} to {D.max() / W:.1f}, mean {D.mean() / W:.1f}, spread at a target (rms) {np.mean(D.std(axis=1)) / W:.1f}")
        print(f"    slower than without grains by (share of the speed, empty block): {0.5 * cu0:.4f} g;  written less empty: {0.5 * (cd0 - cu0):+.4f} g")
        print(f"    so a tenth is lost when the speed is off by {0.5 * cu0 * tenth[(cases[0][0], W)]:.4f} (from b), {0.5 * (cu0 - cd0) * tenth[(cases[3][0], W)]:.4f} (from d, wholly written)")
        one = sums(0.003, 0.5, 0.0)
        print(f"    (e) g = 0.003, half written, timed for the empty block: mean {one.mean():.5f}, weakest {one.min():.5f};  timed with the field off: mean {sums(0.003, 0.0, None).mean():.5f}", flush=True)
    print("what g is: kappa = ((3/2) lambda)^2 C / K, and the share of the volume that is grain at which a tenth is lost")
    print("material     B_k (T)   kappa    one grain to a cell: f, g       f for a tenth lost: (b) field off -> on    (c) shape and loss, width 10    (d) half written    (d) wholly written")
    for name, lam, Ms, rho, c, sides in (("Terfenol-D", 1000e-6, 1.0, 9250.0, 1800.0, (60, 90, 129)), ("Galfenol  ", 250e-6, 1.7, 7800.0, 2800.0, (50, 75, 108))):
        for Bk, side in zip((0.1, 0.03, 0.01), sides):
            K = Bk * Ms / (2 * C_.mu_0)
            kap = (1.5 * lam) ** 2 * rho * c * c / K
            cell = c * 10 / (C_.physical_constants["electron gyromag. ratio"][0] * Bk) / 2
            f1 = (side * 1e-9 / cell) ** 3
            W0 = widths[0]
            print(f"{name}   {Bk:5.2f}    {kap:6.3f}   {f1:.1e}, {kap * f1:.1e}             " + "                   ".join(f"{min(tenth[(cases[i][0], W0)] / kap, 9.99):6.3f}" for i in (0, 1, 2, 3)))


def size_of_the_spot(seeds=(156, 12), radii=(0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0)):
    """H156: how large is the spot that one write turns? H98 counted a cell to every pulse width
    cubed, with one-signed pulses and the threshold between N - 1 and N pulses, and looked on a
    grid half a width apart. Since H115 and H117 the threshold stands at 0.6 of the sum (the
    stream needs that), with pulses that swing both ways, and since H121 every other place we
    followed lay five widths or more from a target. The count of cells (a million in a block a
    hundred pulse lengths across, H130; the table there even has cells half a pulse length
    across) was never tried at this threshold. Here: 98 senders, targets in the middle half, and
    places at the distance r from a target in 14 directions (along the axes and the diagonals).
    (1) The largest sum over time at such a place as a share of the sum at the target, one write
    on a quiet block: the spot of an ideal threshold. (2) Grains following their equation of
    motion at those places (steady field 0.3, the full sum lowering the hold by 0.667), pulses
    10 and 30 of the grain's time units wide. (3) The same places round the first six targets in
    the stream of forty writes one pulse length apart, and (added after the first run, which had
    only that stream) in a stream with a write every three pulse lengths.
    Predictions, written before the run (by hand, senders taken as evenly spread round the
    target: the pulse averaged over shifts from -r to r). (1) The share at r = 0.5, 1, 1.5, 2
    widths is 0.92, 0.73, 0.54, 0.41, each within 0.05; an ideal threshold at 0.6 of the sum
    turns everything within 1.2 to 1.5 widths, one at 0.875 (H98's) within 0.5 to 0.7. (2) The
    grains with the width 30 turn out to the ideal radius or 0.25 short of it; with the width 10
    they stop 0.25 to 0.5 short. (3) In the stream the spot is uneven: of the places at 1 width
    over 0.8 are turned and of those at 2 widths under 0.1, and at 1.25 and 1.5 it is a matter
    of the place. So cells one width apart cannot be written one at a time at this threshold."""
    g_ = np.linspace(0, 1, 5)
    S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
    N, w, full = len(S), 0.01, 0.4 / 0.6
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    d45 = np.array([np.sin(np.pi / 4), 0.0, -np.cos(np.pi / 4)])
    dirs = np.array([v for v in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)) ]
                    + [(a, b, c) for a in (1, -1) for b in (1, -1) for c in (1, -1)], float)
    dirs /= np.linalg.norm(dirs, axis=1)[:, None]
    radii = np.array(radii)
    def places(T):                                                   # (targets, radii, directions, 3)
        return T[:, None, None, :] + w * radii[None, :, None, None] * dirs[None, None, :, :]
    def field(P, T, tk, tt):
        dT = np.linalg.norm(T[:, None, :] - S[None], axis=2)
        dP = np.linalg.norm(P[:, None, :] - S[None], axis=2)
        arr = ((tk[:, None] - dT)[None] + dP[:, None, :]).reshape(len(P), -1)
        amp = (dT[None] / dP[:, None, :]).reshape(len(P), -1)
        E = np.zeros((len(P), len(tt)))
        for p in range(len(P)):
            for i0 in range(0, len(tt), 300):
                E[p, i0:i0 + 300] = np.sum(amp[p][None] * shape((tt[i0:i0 + 300, None] - arr[p][None]) / w), axis=1)
        return E / N
    def follow(E, tt, width):
        scale, dt = width / w, 0.05
        m = np.tile([1e-3, 0.0, 1.0], (len(E), 1)) / np.sqrt(1 + 1e-6)
        step = tt[1] - tt[0]
        def rhs(m_, tau):
            x = (tau - 60.0) / scale / step
            i = int(np.clip(np.floor(x), 0, len(tt) - 2))
            f = min(max(x - i, 0.0), 1.0)
            e = full * ((1 - f) * E[:, i] + f * E[:, i + 1]) if x >= 0 else 0.0 * E[:, 0]
            h = 0.3 * min(tau / 50.0, 1.0) * d45[None] + np.stack([0 * m_[:, 2], 0 * m_[:, 2], (1 - e) * m_[:, 2]], axis=1)
            mxh = np.cross(m_, h)
            return -(mxh + 0.1 * np.cross(m_, mxh)) / 1.01
        for k in range(int((60.0 + (tt[-1] - tt[0]) * scale + 150.0) / dt)):
            tau = k * dt
            k1 = rhs(m, tau); k2 = rhs(m + dt / 2 * k1, tau + dt / 2); k3 = rhs(m + dt / 2 * k2, tau + dt / 2); k4 = rhs(m + dt * k3, tau + dt)
            m = m + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            m /= np.linalg.norm(m, axis=1)[:, None]
        return m[:, 2] < 0
    xs = np.linspace(-6, 6, 2401)
    by_hand = [max(np.mean(shape(x0 + np.linspace(-r, r, 801))) for x0 in xs[::8]) for r in radii]
    cross = lambda r_, v_, lev: float(np.interp(-lev, -np.asarray(v_), r_))
    print("r, in pulse widths:                                      " + "   ".join(f"{r:5.2f}" for r in radii))
    print("by hand (senders evenly round the target):               " + "   ".join(f"{v:5.3f}" for v in by_hand) + f"     0.6 at r = {cross(radii, by_hand, 0.6):.2f}, 0.875 at {cross(radii, by_hand, 0.875):.2f}")
    for seed in seeds:
        rng = np.random.default_rng(seed)
        T_all = 0.25 + 0.5 * rng.random((40, 3))
        # (1) and (2): one write on a quiet block, twelve targets one at a time
        nt_ = 12
        tt1 = np.arange(-8 * w, 8 * w, w / 10)
        share = np.zeros((nt_, len(radii), len(dirs)))
        turned = {10.0: np.zeros(share.shape, bool), 30.0: np.zeros(share.shape, bool)}
        centre = {10.0: 0, 30.0: 0}
        for k in range(nt_):
            P = np.concatenate([T_all[k:k + 1], places(T_all[k:k + 1]).reshape(-1, 3)])
            E = field(P, T_all[k:k + 1], np.array([0.0]), tt1)
            share[k] = (E[1:].max(axis=1) / E[0].max()).reshape(len(radii), len(dirs))
            for width in turned:
                t_ = follow(E, tt1, width)
                centre[width] += int(t_[0])
                turned[width][k] = t_[1:].reshape(len(radii), len(dirs))
        mean = share.mean(axis=(0, 2))
        print(f"set {seed}: one write on a quiet block, {nt_} targets, {len(dirs)} directions")
        print("    (1) share of the sum, mean:                          " + "   ".join(f"{v:5.3f}" for v in mean) + f"     0.6 at r = {cross(radii, mean, 0.6):.2f}, 0.875 at {cross(radii, mean, 0.875):.2f}")
        print("        smallest:                                        " + "   ".join(f"{v:5.3f}" for v in share.min(axis=(0, 2))))
        print("        largest:                                         " + "   ".join(f"{v:5.3f}" for v in share.max(axis=(0, 2))))
        print("        places past 0.6 of the sum (ideal threshold):    " + "   ".join(f"{v:5.3f}" for v in (share >= 0.6).mean(axis=(0, 2))))
        for width in turned:
            print(f"    (2) grains turned, pulse width {width:2.0f}:                   " + "   ".join(f"{v:5.3f}" for v in turned[width].mean(axis=(0, 2))) + f"     targets themselves turned: {centre[width]} of {nt_}", flush=True)
        # (3) the stream of forty
        ns, per = 6, len(radii) * len(dirs)
        P = np.concatenate([T_all, places(T_all[:ns]).reshape(-1, 3)])
        own = np.concatenate([field(P[40 + i * per:40 + (i + 1) * per], T_all[i:i + 1], np.array([0.0]), tt1).max(axis=1) for i in range(ns)])
        for apart in (1.0, 3.0):
            tt = np.arange(0.9, 3.6 + 40 * w * (apart - 1), w / 5)
            E = field(P, T_all, 2.0 + w * apart * np.arange(40), tt)
            ideal = (full * E.max(axis=1) >= 0.4)
            t_ = follow(E, tt, 10.0)
            sh = lambda a: a[40:].reshape(ns, len(radii), len(dirs)).mean(axis=(0, 2))
            more = (E[40:].max(axis=1) - own).reshape(ns, len(radii), len(dirs))
            print(f"    (3) the stream of forty writes {apart:g} pulse lengths apart, places round the first {ns} targets")
            print("        places past the ideal threshold:                 " + "   ".join(f"{v:5.3f}" for v in sh(ideal)) + f"     targets past it: {int(ideal[:40].sum())} of 40")
            print("        grains turned, pulse width 10:                   " + "   ".join(f"{v:5.3f}" for v in sh(t_)) + f"     targets turned: {int(t_[:40].sum())} of 40")
            print("        the other writes add to the largest sum, mean:   " + "   ".join(f"{v:5.3f}" for v in more.mean(axis=(0, 2))))
            print("        the most they add:                               " + "   ".join(f"{v:5.3f}" for v in more.max(axis=(0, 2))), flush=True)


def spot_in_the_stream(seeds=(156, 12), radii=(0.5, 1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0, 6.0), aparts=(1.0, 3.0, 6.0), far=1000):
    """H156, second run: the spot in a stream, round all forty targets. The first run
    (size_of_the_spot) followed the places round six targets a set and its two sets disagreed in
    the stream with a write every three pulse lengths (at one width 0.92 of the grains turned in
    one set and 0.62 in the other; at two widths 0.06 and none): six targets are too few. Here the
    places at the distance r in 14 directions round every one of the forty targets, the streams
    with a write every 1, 3 and 6 pulse lengths, and a thousand places 8 widths or more from every
    target for comparison; grains with pulses 10 time units wide and the ideal threshold. The
    field is built by laying each pulse onto the time grid (as in H131); it is checked against the
    plain sum at the first places.
    Predictions, written before this run and after the first (share of the grains turned): a write
    every pulse length: 0.85 to 0.95 at 1 width, 0.40 to 0.55 at 1.5, 0.15 to 0.25 at 2, under
    0.03 at 3, under 0.02 at 4, and at 6 as far away (under 0.005). Every 3: 0.6 to 0.95 at 1,
    0.08 to 0.25 at 1.5, under 0.07 at 2, under 0.02 at 3. Every 6: over 0.9 at 1, 0.05 to 0.2 at
    1.5, under 0.03 at 2, none at 3 or beyond. Far places: under 0.003 in every stream.
    Seeds can be given on the command line (one run a set, to run the sets side by side)."""
    if len(sys.argv) > 2 and sys.argv[1] == "spot_in_the_stream":
        seeds = tuple(int(a) for a in sys.argv[2:])
    g_ = np.linspace(0, 1, 5)
    S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
    N, w, full = len(S), 0.01, 0.4 / 0.6
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    d45 = np.array([np.sin(np.pi / 4), 0.0, -np.cos(np.pi / 4)])
    dirs = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)] + [(a, b, c) for a in (1, -1) for b in (1, -1) for c in (1, -1)], float)
    dirs /= np.linalg.norm(dirs, axis=1)[:, None]
    radii = np.array(radii)
    step = w / 5
    win = np.arange(int(round(15 * w / step)) + 1)                   # a pulse is laid on from 8 widths before its top to 7 after
    def field(P, T, tk, tt, plain=False):
        dT = np.linalg.norm(T[:, None, :] - S[None], axis=2)
        dP = np.linalg.norm(P[:, None, :] - S[None], axis=2)
        E = np.zeros((len(P), len(tt)))
        for p in range(len(P)):
            arr = ((tk[:, None] - dT) + dP[p][None]).ravel()
            amp = (dT / dP[p][None]).ravel()
            if plain:
                for i0 in range(0, len(tt), 300):
                    E[p, i0:i0 + 300] = np.sum(amp[None] * shape((tt[i0:i0 + 300, None] - arr[None]) / w), axis=1)
                continue
            i0 = np.floor((arr - 8 * w - tt[0]) / step).astype(int)
            idx = i0[:, None] + win[None]
            val = amp[:, None] * shape((tt[0] + step * idx - arr[:, None]) / w)
            ok = (idx >= 0) & (idx < len(tt))
            E[p] = np.bincount(idx[ok], weights=val[ok], minlength=len(tt))
        return E / N
    def follow(E, tt, width=10.0):
        scale, dt = width / w, 0.05
        m = np.tile([1e-3, 0.0, 1.0], (len(E), 1)) / np.sqrt(1 + 1e-6)
        def rhs(m_, tau):
            x = (tau - 60.0) / scale / step
            i = int(np.clip(np.floor(x), 0, len(tt) - 2))
            f = min(max(x - i, 0.0), 1.0)
            e = full * ((1 - f) * E[:, i] + f * E[:, i + 1]) if x >= 0 else 0.0 * E[:, 0]
            h = 0.3 * min(tau / 50.0, 1.0) * d45[None] + np.stack([0 * m_[:, 2], 0 * m_[:, 2], (1 - e) * m_[:, 2]], axis=1)
            mxh = np.cross(m_, h)
            return -(mxh + 0.1 * np.cross(m_, mxh)) / 1.01
        for k in range(int((60.0 + (tt[-1] - tt[0]) * scale + 150.0) / dt)):
            tau = k * dt
            k1 = rhs(m, tau); k2 = rhs(m + dt / 2 * k1, tau + dt / 2); k3 = rhs(m + dt / 2 * k2, tau + dt / 2); k4 = rhs(m + dt * k3, tau + dt)
            m = m + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            m /= np.linalg.norm(m, axis=1)[:, None]
        return m[:, 2] < 0
    print("r, in pulse widths:                                 " + "   ".join(f"{r:5.2f}" for r in radii) + "     far places   targets")
    for seed in seeds:
        rng = np.random.default_rng(seed)
        T = 0.25 + 0.5 * rng.random((40, 3))
        near = (T[:, None, None, :] + w * radii[None, :, None, None] * dirs[None, None, :, :]).reshape(-1, 3)
        pts = 0.25 + 0.5 * rng.random((6 * far, 3))
        pts = pts[np.min(np.linalg.norm(pts[:, None, :] - T[None], axis=2), axis=1) > 8 * w][:far]
        other = np.linalg.norm(near[:, None, :] - T[None], axis=2)
        alone = (np.sort(other, axis=1)[:, 1] > 8 * w).reshape(40, len(radii), len(dirs))   # no second target within 8 widths
        P = np.concatenate([T, near, pts])
        n_near = len(near)
        for apart in aparts:
            tt = np.arange(0.9, 3.6 + 40 * w * (apart - 1), step)
            tk = 2.0 + w * apart * np.arange(40)
            E = field(P, T, tk, tt)
            off = float(np.max(np.abs(E[:60] - field(P[:60], T, tk, tt, plain=True))))
            ideal = full * E.max(axis=1) >= 0.4
            t_ = follow(E, tt)
            sh = lambda a: (a[40:40 + n_near].reshape(40, len(radii), len(dirs)) & alone).sum(axis=(0, 2)) / alone.sum(axis=(0, 2))
            print(f"set {seed}, a write every {apart:g} pulse lengths ({int(alone[:, 0].sum())} to {int(alone[:, -1].sum())} places a radius; laid-on field less plain sum at most {off:.0e})")
            print("    places past the ideal threshold:                " + "   ".join(f"{v:5.3f}" for v in sh(ideal)) + f"     {ideal[40 + n_near:].mean():.4f}       {int(ideal[:40].sum())} of 40")
            print("    grains turned, pulse width 10:                  " + "   ".join(f"{v:5.3f}" for v in sh(t_)) + f"     {t_[40 + n_near:].mean():.4f}       {int(t_[:40].sum())} of 40", flush=True)
            whole = alone.all(axis=(1, 2))                           # targets with every place counted
            per_target = t_[40:40 + n_near].reshape(40, len(radii), len(dirs))[whole].mean(axis=2)
            print(f"    from target to target ({int(whole.sum())} targets with no other within 8 widths of any place), grains turned:")
            print("                                          smallest  " + "   ".join(f"{v:5.3f}" for v in per_target.min(axis=0)))
            print("                                          largest   " + "   ".join(f"{v:5.3f}" for v in per_target.max(axis=0)), flush=True)


def burst_from_a_turning_grain(seeds=(157, 13), rhos=(2.0, 3.0, 4.0), widths=(10.0, 30.0), n_targets=6, dt=0.05, part=None):
    """H157: the burst of sound from a cell as it turns, and its neighbours. H155 took the grains'
    small answers; a grain that turns is not a small answer: its m_z^2 falls from 0.93 to nothing
    and rises again within a few of its own time units, and afterwards it rings. A clump of grains
    of volume V whose m_z^2 changes by s(t) is a source of sound, and at the distance r it lowers
    the hold of other grains by
        e(t) = kappa V s''(t - r/c) / (4 pi c^2 r),
    kappa as in H155 (the same scalar wave: a part of the material that changes its size sends a
    round wave as the second rate of change). With r = rho pulse widths, times in the grain's
    unit and the pulse W of them wide: e = q W^2 s''(tau - rho W) / (4 pi rho), where
    q = kappa V / width^3 is the one number for the clump. One write on a quiet block (98
    senders); the target's grain followed and its s'' taken; then a grain rho widths away (H156:
    cells lie 2 to 4 widths apart), which has what the write leaves there (0.44, 0.29, 0.22 of the
    sum) and the burst when it arrives. All the grains of the clump are taken to turn together,
    which is the worst case.
    Predictions, written before the run. (1) The largest s'' is between 0.1 and 0.3, as the arrow
    passes the plane across its axis; the ringing afterwards is near the written grain's own
    frequency (1.18) and dies in some tens of time units. (2) The lowering part of the burst
    lasts under 5 time units, so it turns a neighbour only by coming on top of what the write
    leaves there: at 2 widths with pulses 10 wide the first neighbour turns when the burst's top
    there is between 0.1 and 0.4, that is q between 0.13 and 0.5; at 3 and 4 widths q must be at
    least 2 and 3 times that. (3) With pulses 30 wide the same burst counts nine times as much
    for a given q (W^2): the first neighbour turns at a q between a fourth and an eighteenth of
    that for the width 10. (4) A written neighbour (standing with the field) is not turned back
    by any burst up to 10 times the q that turns an unwritten one."""
    g_ = np.linspace(0, 1, 5)
    S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
    N, w, full = len(S), 0.01, 0.4 / 0.6
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    d45 = np.array([np.sin(np.pi / 4), 0.0, -np.cos(np.pi / 4)])
    dirs = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], float)
    qs = 10.0 ** np.linspace(-2.5, 1.5, 33)
    tt1 = np.arange(-10 * w, 16 * w, w / 10)
    def field(P, T):
        dT = np.linalg.norm(T[None] - S, axis=1)
        dP = np.linalg.norm(P[:, None, :] - S[None], axis=2)
        return np.sum((dT[None] / dP)[:, :, None] * shape((tt1[None, None, :] + dT[None, :, None] - dP[:, :, None]) / w), axis=1) / N
    def follow(e_half, m, record=False):
        # e_half: the lowering of the hold at every half step, (grains, 2 steps + 1)
        n = (e_half.shape[1] - 1) // 2
        def rhs(m_, e, tau):
            h = 0.3 * min(tau / 50.0, 1.0) * d45[None] + np.stack([0 * m_[:, 2], 0 * m_[:, 2], (1 - e) * m_[:, 2]], axis=1)
            mxh = np.cross(m_, h)
            return -(mxh + 0.1 * np.cross(m_, mxh)) / 1.01
        out = np.zeros((len(m), n + 1)) if record else None
        for k in range(n):
            tau = k * dt
            if record:
                out[:, k] = m[:, 2] ** 2
            e0, e1, e2 = e_half[:, 2 * k], e_half[:, 2 * k + 1], e_half[:, 2 * k + 2]
            k1 = rhs(m, e0, tau); k2 = rhs(m + dt / 2 * k1, e1, tau + dt / 2); k3 = rhs(m + dt / 2 * k2, e1, tau + dt / 2); k4 = rhs(m + dt * k3, e2, tau + dt)
            m = m + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            m /= np.linalg.norm(m, axis=1)[:, None]
        if record:
            out[:, n] = m[:, 2] ** 2
        return m, out
    up = np.array([1e-3, 0.0, 1.0]) / np.sqrt(1 + 1e-6)
    for W in widths:
        scale = W / w
        n = int((60.0 + (tt1[-1] - tt1[0]) * scale + 150.0) / dt)
        tau_half = 0.5 * dt * np.arange(2 * n + 1)
        on_grid = lambda E: np.stack([np.interp((tau_half - 60.0) / scale + tt1[0], tt1, row, left=0.0, right=0.0) for row in E])
        tops, lows, lasts, rings, back = [], [], [], [], {r: np.zeros(len(qs)) for r in rhos}
        left, turned_alone = {r: [] for r in rhos}, {r: 0 for r in rhos}
        count = 0
        turned_by_q = {r: np.zeros(len(qs)) for r in rhos}
        for seed in seeds:
            rng = np.random.default_rng(seed)
            T_all = 0.25 + 0.5 * rng.random((40, 3))
            for k in range(n_targets):
                P = np.concatenate([T_all[k:k + 1]] + [T_all[k][None] + w * r * dirs for r in rhos])
                E = full * on_grid(field(P, T_all[k]))
                m_t, s = follow(E[:1], up[None].copy(), record=True)
                assert m_t[0, 2] < 0
                s = s[0]
                b = np.zeros(n + 1)
                b[1:-1] = (s[2:] - 2 * s[1:-1] + s[:-2]) / dt ** 2
                i_top = int(np.argmax(b))
                tops.append(b.max()); lows.append(b.min())
                lo = hi = i_top                                      # the stretch round the top that is over half its height
                while lo > 0 and b[lo - 1] > 0.5 * b.max():
                    lo -= 1
                while hi < n and b[hi + 1] > 0.5 * b.max():
                    hi += 1
                lasts.append(dt * (hi - lo))
                after = b[i_top + int(15 / dt):i_top + int(55 / dt)]
                zc = np.flatnonzero((after[1:] > 0) != (after[:-1] > 0))
                rings.append(np.pi / (dt * np.mean(np.diff(zc))) if len(zc) > 2 else float("nan"))
                if part == "turning":                                # the burst cut 6 time units after its top
                    b[i_top + int(6 / dt):] = 0.0
                elif part == "ringing":                              # only what comes after that
                    b[:i_top + int(6 / dt)] = 0.0
                b_half = np.interp(tau_half, dt * np.arange(n + 1), b)
                count += len(dirs)
                for j, r in enumerate(rhos):
                    En = E[1 + j * len(dirs):1 + (j + 1) * len(dirs)]
                    left[r].append(En.max(axis=1) / E[0].max())
                    shift = int(round(r * W / (dt / 2)))
                    bs = np.concatenate([np.zeros(shift), b_half[:len(b_half) - shift]])
                    coef = qs * W * W / (4 * np.pi * r)
                    e_all = (En[None, :, :] + coef[:, None, None] * bs[None, None, :]).reshape(-1, len(tau_half))
                    m_n, _ = follow(e_all, np.tile(up, (len(e_all), 1)))
                    t_ = (m_n[:, 2] < 0).reshape(len(qs), len(dirs))
                    m_0, _ = follow(En, np.tile(up, (len(En), 1)))
                    turned_alone[r] += int((m_0[:, 2] < 0).sum())
                    turned_by_q[r] += t_.sum(axis=1)
                    # a written neighbour: the same with the grain standing with the field
                    m_d, _ = follow(e_all, np.tile(up * [1, 1, -1], (len(e_all), 1)))
                    back[r] += (m_d[:, 2] > 0).reshape(len(qs), len(dirs)).sum(axis=1)
        print(f"pulse width {W:g} of the grain's time units; {len(tops)} targets, {count} neighbours a distance")
        print(f"    the burst s'': top {np.mean(tops):.3f} ({min(tops):.3f} to {max(tops):.3f}), deepest {np.mean(lows):.3f}; the top lasts {np.mean(lasts):.1f} time units at half height; ringing afterwards at {np.nanmean(rings):.2f}")
        for r in rhos:
            frac = turned_by_q[r] / count
            i1 = np.flatnonzero(frac > 0)
            ih = np.flatnonzero(frac >= 0.5)
            q1 = qs[i1[0]] if len(i1) else float("nan")
            qh = qs[ih[0]] if len(ih) else float("nan")
            per_q = W * W / (4 * np.pi * r) * np.mean(tops)
            holes = int(np.sum(np.diff(frac) < 0))
            print(f"    {r:g} widths away: the write leaves {np.mean(np.concatenate(left[r])):.3f} of the sum there (turned by the write alone: {turned_alone[r]} of {count}); the burst's top there is {per_q:.2f} q")
            print(f"        first neighbour turned at q = {q1:.3f} (burst's top {q1 * per_q:.3f}), half of them at q = {qh:.3f} (top {qh * per_q:.3f}); written neighbours turned back: first at q = {(qs[np.flatnonzero(back[r])[0]] if back[r].any() else float('nan')):.3f}, at any q up to ten times the first turning: {int(back[r][qs <= 10 * q1].sum())} of {count * int((qs <= 10 * q1).sum())}; steps down in the share turned as q grows: {holes}")
            print("        share turned at q = " + ", ".join(f"{q_:.3g}: {f_:.2f}" for q_, f_ in zip(qs[::4], frac[::4])), flush=True)


def burst_parts():
    """H157, added after the first run: which part of the burst turns the neighbour. With pulses 30
    wide the first neighbour turned at a burst whose top is under the threshold (0.32 to 0.36 of
    0.4) although the top lasts 3 time units; and the ringing after the turning was at 0.84 there
    and at 1.19 for the width 10, the unwritten neighbour's own frequency being 0.73. Read after
    the fact: it is the ringing that turns the neighbour, the better the nearer it is to the
    neighbour's own frequency. Tried here by cutting the burst 6 time units after its top and
    sending the two parts apart (two targets a set, neighbours 2 widths away); and the whole
    burst once more with the time step halved.
    Predictions, written before this run: with the width 30 the ringing alone turns the first
    neighbour at the q of the whole burst or one step of the scan above it (a step is a factor
    1.33), and the turning alone needs at least 3 times that q; with the width 10 either part
    alone needs the q of the whole burst or up to twice that."""
    for part in ("turning", "ringing", None):
        print(f"=== the part sent: {part or 'the whole burst'}")
        burst_from_a_turning_grain(rhos=(2.0,), n_targets=2, part=part)
    print("=== the whole burst, time step halved, width 10")
    burst_from_a_turning_grain(rhos=(2.0,), widths=(10.0,), n_targets=2, dt=0.025)


def reading_close_cells(seeds=(158, 14), spacings=(2.0, 3.0, 4.0, 6.0), modes=("quiet", 1.0, 3.0), give=False, quiet_from=62.0):
    """H158: reading cells that lie 2 to 4 pulse widths apart. H123 to H132 read cells scattered
    some 14 widths apart; H156 put the cells 2 to 4 widths apart, and there a read's pulses reach
    the neighbours too (0.44, 0.32, 0.25 of the sum at 2, 3, 4 widths), they lean, and the array,
    which listens the way it sends, hears them with the cell it is listening to. Cells on a
    5 x 5 x 5 lattice with the spacing a in the middle of the block of H115 (98 senders), one
    grain to a cell, reading strength 0.2, pulses 10 time units wide; the 27 inner cells, which
    have all their neighbours, are scored. A grain's answer does not depend on the other grains
    here (H155, H157: not for clumps this small), so what is heard is the sum of what each cell
    sends, up or down, and every bit pattern can be scored from two runs (all up, all down).
    Read one cell at a time on a quiet block, and all 125 in a stream in random order, a read
    every 1 and every 3 pulse lengths. Four listeners: the plain one of H123 (the quiet up
    grain's answer plus a level and a slope, the line halfway); the one who knows what was sent
    (H132) and takes the cell alone; the same who counts every other cell in at one half; and
    after two rounds in which the others are counted in as they were read. And two laws for the
    sound: the grain's m_z^2 itself, s, as H123 to H132 took it, and its second rate of change,
    s'', which is what a small source sends by H157's law.
    Predictions, written before the run (by hand: a neighbour's lean times how well the listening
    is aimed at it, summed over the lattice). (1) What the other cells send into a cell's read
    (random bits, rms over the listening window) against the cell's own up-less-down answer, law
    s, quiet block: over 0.5 at 2 widths, under 0.2 at 6 (both taken less a level and a slope, as
    the listeners take them; a first trial of one stream had counted the level in). (2) The plain listener on random bits,
    quiet block: under 80 % right at 2 and 3 widths, at least 95 % at 6. (3) The listener who
    knows and takes the cell alone is within 10 points of the plain one at 2 widths. (4) With the
    others counted in at one half: at least 90 % at 2 widths and 97 % from 3 on; after two rounds
    every bit right, at every spacing, in every pattern, quiet or in a stream. (5) With the law
    s'' the others' part is smaller than with s at every spacing, and the plain listener reads
    more right at 3 widths than with s. (6) No grain is turned by any of the reading, and the
    largest lowering of the hold stays under 0.35.
    Noted while the run was going: the two laws are one sound heard two ways. The listening is a
    sum of delayed signals, so what is heard under s'' is the second rate of change of what is
    heard under s; a listener who fits s with a level and a slope is one who has summed the
    sound twice and does not know the two constants. So H123 to H132 stand as a listener who
    sums twice, and the question here is whether that or the sound as it comes reads better.
    Seeds can be given on the command line (one run a set).
    Corrected in H163: on the quiet block the records first began 8 pulse widths (80 time units)
    before the read, and the far cells, gathered with delays up to 416 time units, were heard
    partly from the grains' start-up and the zeros before the record. quiet_from (in pulse
    widths) now sets the start, 62 by default; quiet_from=8 gives the first published figures."""
    if len(sys.argv) > 2 and sys.argv[1] == "reading_close_cells":
        seeds = tuple(int(a_) for a_ in sys.argv[2:])
    g_ = np.linspace(0, 1, 5)
    S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
    N, w, width, strength = len(S), 0.01, 10.0, 0.2
    scale, dt, rec = width / w, 0.05, 10
    step = w / 5
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    d45 = np.array([np.sin(np.pi / 4), 0.0, -np.cos(np.pi / 4)])
    off = np.linspace(-3 * w, 4 * w, 141)                            # half a time unit apart
    win = np.arange(int(round(15 * w / step)) + 1)
    def follow(E, up, tt):
        m = np.where(up[:, None], 1.0, -1.0) * np.tile([1e-3, 0.0, 1.0], (len(up), 1)) / np.sqrt(1 + 1e-6)
        def rhs(m_, tau):
            x = (tau - 60.0) / scale / step
            i = int(np.clip(np.floor(x), 0, len(tt) - 2))
            f = min(max(x - i, 0.0), 1.0)
            e = (1 - f) * E[:, i] + f * E[:, i + 1] if x >= 0 else 0.0 * E[:, 0]
            h = 0.3 * min(tau / 50.0, 1.0) * d45[None] + np.stack([0 * m_[:, 2], 0 * m_[:, 2], (1 - e) * m_[:, 2]], axis=1)
            mxh = np.cross(m_, h)
            return -(mxh + 0.1 * np.cross(m_, mxh)) / 1.01
        out, rest = [], None
        for k in range(int((60.0 + (tt[-1] - tt[0]) * scale + 100.0) / dt)):
            tau = k * dt
            if tau >= 60.0 and rest is None:
                rest = m[:, 2] ** 2
            if rest is not None and k % rec == 0:
                out.append(m[:, 2] ** 2 - rest)
            k1 = rhs(m, tau); k2 = rhs(m + dt / 2 * k1, tau + dt / 2); k3 = rhs(m + dt / 2 * k2, tau + dt / 2); k4 = rhs(m + dt * k3, tau + dt)
            m = m + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            m /= np.linalg.norm(m, axis=1)[:, None]
        s = np.array(out).T
        return m[:, 2], s, tt[0] + dt * rec * np.arange(s.shape[1]) / scale
    def field(dP, cells, tk, tt):                                    # each pulse laid onto the time grid (H131)
        E = np.zeros((len(dP), len(tt)))
        for p in range(len(dP)):
            arr = ((tk[:, None] - dP[cells]) + dP[p][None]).ravel()
            amp = (dP[cells] / dP[p][None]).ravel()
            idx = np.floor((arr - 8 * w - tt[0]) / step).astype(int)[:, None] + win[None]
            val = amp[:, None] * shape((tt[0] + step * idx - arr[:, None]) / w)
            ok = (idx >= 0) & (idx < len(tt))
            E[p] = np.bincount(idx[ok], weights=val[ok], minlength=len(tt))
        return E * strength / N
    def heard_from(dP, foci, tk, s, ts):                             # (foci, cells, window): what each cell sends into each focus
        H = np.zeros((len(foci), len(dP), len(off)))
        for a_, k in enumerate(foci):
            taus = tk[a_] + off
            norm = np.sum(1 / dP[k])
            for p in range(len(dP)):
                H[a_, p] = np.sum(np.interp(taus[:, None] + dP[k][None] - dP[p][None], ts, s[p], left=0.0, right=0.0) / dP[p][None], axis=1) / norm
        return H
    d2 = lambda A: (A[..., 2:] - 2 * A[..., 1:-1] + A[..., :-2]) / (off[1] - off[0]) ** 2 * w * w / width ** 2   # per time unit squared
    tt0 = np.arange(-8 * w, 16 * w, step)
    _, sq, tsq = follow(np.tile(strength * shape(tt0 / w), (2, 1)), np.array([True, False]), tt0)
    tmpl, tdn = np.interp(off, tsq, sq[0]), np.interp(off, tsq, sq[1])
    laws = {}
    for law, f in (("s", lambda A: A), ("s''", d2)):
        tu, td = f(tmpl), f(tdn)
        o = off[:len(tu)] if law == "s" else off[1:-1]
        X = np.stack([tu, np.ones(len(tu)), (o - o.mean()) / w], axis=1)
        laws[law] = (f, X, 0.5 * (1 + float(np.linalg.lstsq(X, td, rcond=None)[0][0])))
    ii = np.array([[a_, b_, c_] for a_ in range(-2, 3) for b_ in range(-2, 3) for c_ in range(-2, 3)])
    inner = np.flatnonzero(np.abs(ii).max(axis=1) <= 1)
    mid = int(np.flatnonzero(np.abs(ii).max(axis=1) == 0)[0])
    given = []
    for seed in seeds:
        rng = np.random.default_rng(seed)
        centre = 0.35 + 0.3 * rng.random(3)
        pats = {f"random {i + 1}": rng.integers(0, 2, len(ii)).astype(bool) for i in range(3)}     # True: written (down)
        pats["empty"] = np.zeros(len(ii), bool)
        pats["full"] = np.ones(len(ii), bool)
        pats["chequered"] = ii.sum(axis=1) % 2 == 0
        pats["one written"] = np.arange(len(ii)) == mid
        pats["one empty"] = np.arange(len(ii)) != mid
        order = rng.permutation(len(ii))
        for a in spacings:
            dP = np.linalg.norm((centre[None] + a * w * ii)[:, None, :] - S[None], axis=2)
            for mode in modes:
                if mode == "quiet":
                    foci, turned, most = inner, 0, 0.0
                    Hu = np.zeros((len(foci), len(ii), len(off))); Hd = np.zeros_like(Hu)
                    tq = np.arange(-quiet_from * w, 16 * w, step)   # records begin early enough for the farthest cell's delay (H163)
                    for a_, k in enumerate(foci):
                        E = field(dP, np.array([k]), np.array([0.0]), tq)
                        mz_u, s_u, ts = follow(E, np.ones(len(ii), bool), tq)
                        mz_d, s_d, _ = follow(E, np.zeros(len(ii), bool), tq)
                        turned += int((mz_u < 0).sum() + (mz_d > 0).sum()); most = max(most, E.max())
                        Hu[a_] = heard_from(dP, [k], np.array([0.0]), s_u, ts)[0]
                        Hd[a_] = heard_from(dP, [k], np.array([0.0]), s_d, ts)[0]
                    name = "one read at a time, quiet block"
                else:
                    foci = np.arange(len(ii))
                    tk = np.zeros(len(ii)); tk[order] = 2.0 + mode * w * np.arange(len(ii))
                    tt = np.arange(0.9, 3.2 + mode * w * len(ii), step)
                    E = field(dP, foci, tk, tt)
                    mz_u, s_u, ts = follow(E, np.ones(len(ii), bool), tt)
                    mz_d, s_d, _ = follow(E, np.zeros(len(ii), bool), tt)
                    turned, most = int((mz_u < 0).sum() + (mz_d > 0).sum()), E.max()
                    Hu, Hd = heard_from(dP, foci, tk, s_u, ts), heard_from(dP, foci, tk, s_d, ts)
                    name = f"stream of 125 reads, one every {mode:g} pulse lengths"
                if give:                                             # hand the stream on (H160); streams only
                    given.append(dict(seed=seed, a=a, mode=mode, pats=pats, Hu=Hu, Hd=Hd, dP=dP, tk=tk, inner=inner))
                    continue
                print(f"set {seed}, cells {a:g} widths apart, {name}: grains turned by the reading {turned}, largest lowering of the hold {most:.3f}")
                for law, (f, X, line) in laws.items():
                    Fu, Fd = f(Hu), f(Hd)
                    self_ = np.array([np.flatnonzero(foci == k)[0] for k in inner])       # rows of the inner cells among the foci
                    own = np.array([Fu[r, k] - Fd[r, k] for r, k in zip(self_, inner)])   # (27, window): up less down, the cell itself
                    res = {}
                    for pname, bits in pats.items():
                        up = ~bits
                        parts = np.where(up[None, :, None], Fu, Fd)                       # (foci, cells, window)
                        heard = parts.sum(axis=1)
                        def read(est):                                                   # est: None (cell alone), 0.5, or the bits as read
                            out = np.zeros(len(foci))
                            for r in range(len(foci)):
                                k = foci[r]
                                y = heard[r] - Fd[r, k]
                                if est is not None:
                                    others = 0.5 * (Fu[r] + Fd[r]) if isinstance(est, float) else np.where(est[:, None], Fu[r], Fd[r])
                                    y = y - (others.sum(axis=0) - others[k])
                                Xk = np.stack([Fu[r, k] - Fd[r, k], X[:, 1], X[:, 2]], axis=1)
                                out[r] = np.linalg.lstsq(Xk, y, rcond=None)[0][0]
                            return out
                        plain = np.array([np.linalg.lstsq(X, heard[r], rcond=None)[0][0] for r in self_]) > line
                        alone = read(None)[self_] > 0.5
                        sh0 = read(0.5)
                        r0 = sh0[self_] > 0.5
                        if mode == "quiet":
                            r2 = None
                        else:
                            est = sh0 > 0.5
                            for _ in range(2):
                                est = read(est) > 0.5
                            r2 = est[self_]
                        flat = lambda v: v - X[:, 1:] @ np.linalg.lstsq(X[:, 1:], v, rcond=None)[0]   # less a level and a slope, as the listeners take them
                        oth = np.array([np.sqrt(np.mean(flat(heard[r] - parts[r, k]) ** 2)) / np.sqrt(np.mean(flat(o_) ** 2)) for r, k, o_ in zip(self_, inner, own)])
                        u_in = up[inner]
                        res[pname] = (int((plain == u_in).sum()), int((alone == u_in).sum()), int((r0 == u_in).sum()), None if r2 is None else int((r2 == u_in).sum()), oth.mean(),
                                      sh0[self_][u_in].min() if u_in.any() else np.nan, sh0[self_][~u_in].max() if (~u_in).any() else np.nan)
                    rnd = [res[f"random {i + 1}"] for i in range(3)]
                    tot = lambda j: sum(r_[j] for r_ in rnd)
                    two = "" if rnd[0][3] is None else f", after two rounds {tot(3)}"
                    print(f"    law {law:3s} random bits (81 cells): the others' part {np.mean([r_[4] for r_ in rnd]):.2f} of the cell's own; right: plain {tot(0)}, knowing, cell alone {tot(1)}, others at one half {tot(2)}{two}; at one half the lowest up cell {min(r_[5] for r_ in rnd):+.2f}, the highest down cell {max(r_[6] for r_ in rnd):+.2f}")
                    print("            other patterns (27 cells; plain / cell alone / others at one half" + ("" if rnd[0][3] is None else " / two rounds") + "): " +
                          ";  ".join(f"{pn} {r_[0]} / {r_[1]} / {r_[2]}" + ("" if r_[3] is None else f" / {r_[3]}") for pn, r_ in res.items() if not pn.startswith("random")), flush=True)
    if give:
        return given, (tmpl, tdn)


def older_reads_as_it_comes(parts=("A", "B", "C"), rec=10, n_off=141, give=False):
    """H159: the older reading tests with the sound taken as it comes. H158 found that the listener
    of H123 to H132 is one who has summed the sound twice (it fits m_z^2 with a level and a slope),
    and that with cells close together the sound as it comes (the second rate of change, which is
    what a small source sends, H157) reads far better. Here the older streams are read again both
    ways: A, the twelve streams of H129 and H132 (sets 129 and 8, random bits and the empty block,
    three orders; then: plain 464 of 480, knowing 475); B, the two reads of H127's chain (sets 127
    and 6, the pattern and the emptied block; then 40, 39 and 39, 37); C, H123's streams (sets
    123, 2, 3 at the strengths 0.2 and 0.3; then 40, 40, 38 and 40, 39, 38). Forty cells some 14
    pulse widths apart and some 86 other places, all empty; reads one pulse length apart. A
    grain's answer does not depend on the other grains, so each stream is run with all cells up
    and with all down and every pattern scored from that (as in H158). Listeners: the plain one
    (H123), the one who knows what was sent and takes the cell alone (H132), and that one with
    the other cells counted in at one half and then twice as read (H158; the other places are
    taken as known to be empty).
    Predictions, written before the run. (1) On the old window (71 points) and summed twice the
    counts are the old ones, stream by stream: A plain 39, 40, 38; 38, 40, 38; 37, 39, 39; 40, 39,
    37 and knowing 40, 40, 40; 40, 40, 40; 39, 39, 39; 40, 39, 39; B 40, 39 and 39, 37; C 40, 40,
    38 and 40, 39, 38. (2) The plain listener with the sound as it comes reads at least as many
    of the random bits (A: 232 of 240 or more) and fewer of the empty block (A: under 232), as
    H158's streams hinted. (3) The listener who knows, cell alone, with the sound as it comes:
    every bit right in all 22 streams, the up cells' shares over 0.7 and the down cells' under
    0.3 (summed twice they ran from 0.30 to 2.06 and from -0.24 to 0.88). (4) What the others
    send into a cell's read, less a level and a slope, is smaller as it comes than summed twice
    in every stream, by a factor 1.5 or more on average. (5) With the others counted in and two
    rounds every bit is right, both ways.
    After the first run (the plain listener with the sound as it comes read worse, not better,
    and worst at the strength 0.3: 29, 33, 34 of 40), a guess at the cause, written before the
    second run as a prediction: (6) the fault is in the cell's own answer, which in a stream is
    not the quiet one the plain listener fits (the grain is shaken by the pulses passing to the
    other cells, and the second rate of change weighs fast shaking more). So with the others'
    sound taken away the plain listener as it comes still makes at least two thirds of its
    misreads, and with the cell's own answer put back to the quiet one and the others' sound
    kept it makes under a third of them.
    A check with the time grid twice as fine (parts B and C with rec=5, n_off=281) gives the
    same counts and the shares within 0.01."""
    g_ = np.linspace(0, 1, 5)
    S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
    N, w, width = len(S), 0.01, 10.0
    scale, dt = width / w, 0.05
    step = w / 5
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    d45 = np.array([np.sin(np.pi / 4), 0.0, -np.cos(np.pi / 4)])
    off = np.linspace(-3 * w, 4 * w, n_off)
    thin = (n_off - 1) // 70                                         # every thin-th point is the old window
    win = np.arange(int(round(15 * w / step)) + 1)
    def follow(E, up, tt):
        m = np.where(up[:, None], 1.0, -1.0) * np.tile([1e-3, 0.0, 1.0], (len(up), 1)) / np.sqrt(1 + 1e-6)
        def rhs(m_, tau):
            x = (tau - 60.0) / scale / step
            i = int(np.clip(np.floor(x), 0, len(tt) - 2))
            f = min(max(x - i, 0.0), 1.0)
            e = (1 - f) * E[:, i] + f * E[:, i + 1] if x >= 0 else 0.0 * E[:, 0]
            h = 0.3 * min(tau / 50.0, 1.0) * d45[None] + np.stack([0 * m_[:, 2], 0 * m_[:, 2], (1 - e) * m_[:, 2]], axis=1)
            mxh = np.cross(m_, h)
            return -(mxh + 0.1 * np.cross(m_, mxh)) / 1.01
        out, rest = [], None
        for k in range(int((60.0 + (tt[-1] - tt[0]) * scale + 100.0) / dt)):
            tau = k * dt
            if tau >= 60.0 and rest is None:
                rest = m[:, 2] ** 2
            if rest is not None and k % rec == 0:
                out.append(m[:, 2] ** 2 - rest)
            k1 = rhs(m, tau); k2 = rhs(m + dt / 2 * k1, tau + dt / 2); k3 = rhs(m + dt / 2 * k2, tau + dt / 2); k4 = rhs(m + dt * k3, tau + dt)
            m = m + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            m /= np.linalg.norm(m, axis=1)[:, None]
        s = np.array(out).T
        return m[:, 2], s, tt[0] + dt * rec * np.arange(s.shape[1]) / scale
    tt = np.arange(0.9, 3.6, step)
    d2 = lambda A: (A[..., 2:] - 2 * A[..., 1:-1] + A[..., :-2]) / (off[1] - off[0]) ** 2 * w * w / width ** 2
    quiet, given = {}, []
    def ways(strength):
        _, sq, tsq = follow(np.tile(strength * shape((tt - 2.0) / w), (2, 1)), np.array([True, False]), tt)
        tmpl, tdn = np.interp(2.0 + off, tsq, sq[0]), np.interp(2.0 + off, tsq, sq[1])
        quiet[strength] = (tmpl, tdn)
        out = {}
        for name, f in (("summed twice, old window", lambda A: A[..., ::thin]), ("summed twice", lambda A: A), ("as it comes", d2)):
            tu, td = f(tmpl), f(tdn)
            o = np.linspace(-3, 4, len(tu)) if name != "as it comes" else off[1:-1] / w
            X = np.stack([tu, np.ones(len(tu)), o], axis=1)
            out[name] = (f, X, 0.5 * (1 + float(np.linalg.lstsq(X, td, rcond=None)[0][0])), td)
        return out
    def stream(seed, order_no, strength):
        rng = np.random.default_rng(seed)
        T = 0.25 + 0.5 * rng.random((40, 3))
        pts = 0.25 + 0.5 * rng.random((100, 3))
        pts = pts[np.min(np.linalg.norm(pts[:, None, :] - T[None], axis=2), axis=1) > 5 * w]
        bits = rng.integers(0, 2, 40).astype(bool)
        order = [np.arange(40), rng.permutation(40), rng.permutation(40)][order_no]
        P = np.concatenate([T, pts])
        dP = np.linalg.norm(P[:, None, :] - S[None], axis=2)
        tk = np.zeros(40); tk[order] = 2.0 + w * np.arange(40)
        E = np.zeros((len(P), len(tt)))
        for p in range(len(P)):                                      # each pulse laid onto the time grid
            arr = ((tk[:, None] - dP[:40]) + dP[p][None]).ravel()
            amp = (dP[:40] / dP[p][None]).ravel()
            idx = np.floor((arr - 8 * w - tt[0]) / step).astype(int)[:, None] + win[None]
            val = amp[:, None] * shape((tt[0] + step * idx - arr[:, None]) / w)
            ok = (idx >= 0) & (idx < len(tt))
            E[p] = np.bincount(idx[ok], weights=val[ok], minlength=len(tt))
        E *= strength / N
        ones = np.ones(len(P), bool)
        dn = ones.copy(); dn[:40] = False
        mz_u, s_u, ts = follow(E, ones, tt)
        mz_d, s_d, _ = follow(E, dn, tt)
        H = []
        for s in (s_u, s_d):
            Hs = np.zeros((40, len(P), len(off)))
            for k in range(40):
                taus, norm = tk[k] + off, np.sum(1 / dP[k])
                for p in range(len(P)):
                    Hs[k, p] = np.sum(np.interp(taus[:, None] + dP[k][None] - dP[p][None], ts, s[p], left=0.0, right=0.0) / dP[p][None], axis=1) / norm
            H.append(Hs)
        return bits, H[0], H[1], int((mz_u < 0).sum() + (mz_d[:40] > 0).sum() + (mz_d[40:] < 0).sum()), dP[:40], tk
    def score(Hu, Hd, bits, way):
        f, X, line, td = way
        Fu, Fd = f(Hu), f(Hd)
        up = np.concatenate([~bits, np.ones(Fu.shape[1] - 40, bool)])
        parts_ = np.where(up[None, :, None], Fu, Fd)
        heard = parts_.sum(axis=1)
        fit = lambda Y: np.array([np.linalg.lstsq(X, Y[k], rcond=None)[0][0] for k in range(40)])
        plain = fit(heard) > line
        own = np.array([parts_[k, k] for k in range(40)])
        quiet = np.where(up[:40, None], X[:, 0][None], td[None])
        p_own, p_quiet = fit(own) > line, fit(heard - own + quiet) > line
        def read(est):
            out = np.zeros(40)
            for k in range(40):
                y = heard[k] - Fd[k, k]
                if est is not None:
                    others = Fu[k].copy()                            # the other places are known to be empty
                    others[:40] = 0.5 * (Fu[k, :40] + Fd[k, :40]) if isinstance(est, float) else np.where(est[:, None], Fu[k, :40], Fd[k, :40])
                    y = y - (others.sum(axis=0) - others[k])
                Xk = np.stack([Fu[k, k] - Fd[k, k], X[:, 1], X[:, 2]], axis=1)
                out[k] = np.linalg.lstsq(Xk, y, rcond=None)[0][0]
            return out
        sh = read(None)
        est = read(0.5) > 0.5
        half = est.copy()
        for _ in range(2):
            est = read(est) > 0.5
        flat = lambda v: v - X[:, 1:] @ np.linalg.lstsq(X[:, 1:], v, rcond=None)[0]
        oth = np.mean([np.sqrt(np.mean(flat(heard[k] - parts_[k, k]) ** 2)) / np.sqrt(np.mean(flat(Fu[k, k] - Fd[k, k]) ** 2)) for k in range(40)])
        u = ~bits
        return (int((plain == u).sum()), int(((sh > 0.5) == u).sum()), int((half == u).sum()), int((est == u).sum()), oth,
                sh[u].min() if u.any() else np.nan, sh[u].max() if u.any() else np.nan, sh[bits].min() if bits.any() else np.nan, sh[bits].max() if bits.any() else np.nan,
                int((p_own == u).sum()), int((p_quiet == u).sum()), fit(own)[u].min() if u.any() else np.nan, line)
    cases = []
    if "A" in parts:
        cases += [("A", seed, o, 0.2, ("random bits", "empty block")) for seed in (129, 8) for o in range(3)]
    if "B" in parts:
        cases += [("B", seed, 0, 0.2, ("random bits", "empty block")) for seed in (127, 6)]
    if "C" in parts:
        cases += [("C", seed, 0, st, ("random bits",)) for st in (0.2, 0.3) for seed in (123, 2, 3)]
    wy = {st: ways(st) for st in sorted({c[3] for c in cases})}
    if not give:
        print("columns for each way of hearing: plain; knowing, cell alone; others at one half; two rounds (right of 40); the others' part; knowing listener's shares, up cells (lowest, highest); down cells (lowest, highest)")
    totals = {}
    for part, seed, o, st, pats in cases:
        bits, Hu, Hd, turned, dPc, tk = stream(seed, o, st)
        if give:                                                     # hand the streams on (H160)
            given += [dict(part=part, seed=seed, order=o, strength=st, pattern=pat, bits=bits if pat == "random bits" else np.zeros(40, bool), Hu=Hu, Hd=Hd, dP=dPc, tk=tk) for pat in pats]
            continue
        for pat in pats:
            b = bits if pat == "random bits" else np.zeros(40, bool)
            print(f"{part}  set {seed:3d}, order {o + 1}, strength {st}, {pat} ({int((~b).sum())} empty cells); grains turned by the reading {turned}")
            for name, way in wy[st].items():
                r = score(Hu, Hd, b, way)
                key = (part, pat, name)
                totals[key] = [a_ + b_ for a_, b_ in zip(totals.get(key, [0] * 7), list(r[:4]) + [40, r[9], r[10]])]
                print(f"      {name:25s} {r[0]:2d}   {r[1]:2d}   {r[2]:2d}   {r[3]:2d}    {r[4]:5.2f}    {r[5]:+.2f}, {r[6]:+.2f}    " + (f"{r[7]:+.2f}, {r[8]:+.2f}" if b.any() else "     -     ")
                      + f"    plain with the cell's own sound only {r[9]:2d}, with the quiet answer and the others' sound {r[10]:2d}; lowest share of the quiet answer in an empty cell's own {r[11]:+.2f} (line {r[12]:.2f})", flush=True)
    if give:
        return given, quiet
    print("totals (plain; knowing, cell alone; others at one half; two rounds; of; plain with the cell's own sound only; plain with the quiet answer and the others' sound)")
    for (part, pat, name), v in totals.items():
        print(f"    {part}  {pat:12s} {name:25s} {v[0]:3d}   {v[1]:3d}   {v[2]:3d}   {v[3]:3d}   {v[4]}   {v[5]:3d}   {v[6]:3d}")


def noise_in_the_listening(cache=None, draws=1000, seed=160, parts=("A", "B", "C"), spacings=(2.0, 3.0), fine=None):
    """H160: noise in the listening. H158 and H159 had none, and then the sound as it comes and
    the sound summed twice are the same information. Here every listener's record carries noise,
    independent from listener to listener and from sample to sample (a sample every half time
    unit, twenty to a pulse width), flat in what the listener's sensor measures. Three kinds of
    sensor: one that measures the sound as it comes (the second rate of change of m_z^2: a
    pressure, a strain or a velocity at a far listener), one that measures it summed once (a
    displacement there, H164), one that measures it summed twice (no common sensor in the far
    field). The noise is given as sigma_1: its size in one sample at one listener over
    the top of a cell's own up-less-down answer there (quiet answer, in the sensor's own
    quantity, at the mean of one over the distance). The array adds its 98 records, which gains
    the square root of 98; the fit over the window gains the rest. Streams: the 22 of H159 (cells
    some 14 pulse widths apart) and the lattices of H158 with cells 2 and 3 widths apart and a
    read every 3 pulse lengths (two sets; three random patterns, the empty and the full block).
    Listeners as in H159, each both ways (fitting the sound as it comes, or summed twice): the
    plain one, the one who knows and takes the cell alone, the others counted in at one half,
    two rounds, and for a floor the one who is told all the other cells. A fit is linear in what
    is heard, so a cell's share gets a Gaussian error whose size is worked out exactly, and the
    misreads of the one-pass listeners are sums of tail areas; the two rounds are drawn (the
    same noise in every round). Checked by drawing the 98 records themselves.
    Predictions, written before the run, by hand (the answer's shape taken as a swing of the
    pulse's length; the worst cells' margins from H159). (1) Noise flat as the sound comes,
    cells far apart, strength 0.2, listening as it comes: the listener who knows, cell alone,
    misreads 1 % of the bits at sigma_1 between 1 and 6; told all the others, between 5 and 20;
    two rounds within a factor 1.5 of that. (2) With that noise the listener who sums twice
    stands 2 to 6 times less (two rounds). (3) With noise flat in the sound summed twice the
    order turns: listening as it comes stands 1.3 to 3 times less. (4) With noise flat in the
    sound summed once the two are within a factor 1.5. (5) Cells close (noise flat as it comes,
    two rounds, as it comes): at 3 widths within a factor 1.5 of the cells far apart, at 2
    widths between 0.3 and 1 of it. (6) The plain listener's misreads without noise stand, and
    noise of sigma_1 = 1 adds under one point of a hundred to them (as it comes, both ways).
    Checked after the run with samples twice as close (H127's streams): what is stood goes as
    the square root of the samples a time unit (noise of one strength a unit of band) in five
    of the six pairs of noise and listening; listening as it comes to noise flat in the sound
    summed twice stands less the wider the band (1.05 to 0.73), the second difference letting
    in the noise above the answer's own frequencies."""
    import os
    import pickle
    from scipy.special import ndtr
    if cache and os.path.exists(cache):
        with open(cache, "rb") as fh:
            far, quiet_far, close, quiet_close = pickle.load(fh)
    elif not parts and not spacings:
        far, quiet_far, close, quiet_close = [], {}, [], None
    else:
        far, quiet_far = older_reads_as_it_comes(parts=parts, give=True)
        close, quiet_close = reading_close_cells(seeds=(158, 14), spacings=spacings, modes=(3.0,), give=True) if spacings else ([], None)
        if cache:
            with open(cache, "wb") as fh:
                pickle.dump((far, quiet_far, close, quiet_close), fh, protocol=4)
    g_ = np.linspace(0, 1, 5)
    N, w, W = 98, 0.01, 10.0
    rng = np.random.default_rng(seed)
    grid = np.geomspace(0.03, 300.0, 33)
    def maps(n):                                                     # from flat noise in the sensor's quantity to the noise in each fit
        dtau = 70.0 / (n - 1)
        e = np.eye(n)
        D2 = e[2:] - 2 * e[1:-1] + e[:-2]
        Dm = np.eye(n - 1)[1:] - np.eye(n - 1)[:-1]
        L1, L1b = np.tril(np.ones((n, n - 1)), -1), np.tril(np.ones((n - 1, n - 2)), -1)
        return dtau, {"as it comes": {0: np.eye(n - 2), 1: Dm / dtau, 2: D2 / dtau ** 2},
                      "summed twice": {0: dtau ** 2 * L1 @ L1b, 1: dtau * L1, 2: e}}
    def tops(tq, n):                                                 # top of the quiet up-less-down answer in each sensor's quantity
        dtau = 70.0 / (n - 1)
        d = tq[0] - tq[1]
        return {2: np.abs(d).max(), 1: np.abs(np.diff(d)).max() / dtau, 0: np.abs(d[2:] - 2 * d[1:-1] + d[:-2]).max() / dtau ** 2}
    def account(Hu, Hd, bits, tq):
        K, P, n = Hu.shape
        C = len(bits)
        dtau, M = maps(n)
        upf = np.concatenate([~bits, np.ones(P - C, bool)])
        out = {}
        for dom in ("as it comes", "summed twice"):
            f = (lambda A: (A[..., 2:] - 2 * A[..., 1:-1] + A[..., :-2]) / dtau ** 2) if dom == "as it comes" else (lambda A: A)
            Fu, Fd = f(Hu), f(Hd)
            m = Fu.shape[-1]
            o = np.linspace(-1, 1, m)
            X = np.stack([f(tq[0]), np.ones(m), o], axis=1)
            cp = np.linalg.pinv(X)[0]
            heard = np.where(upf[None, :, None], Fu, Fd).sum(axis=1)
            a, B, alone = np.zeros(K), np.zeros((K, C)), np.zeros(K)
            cM = {q: np.zeros((K, M[dom][q].shape[1])) for q in (0, 1, 2)}
            for r in range(K):
                c = np.linalg.pinv(np.stack([Fu[r, r] - Fd[r, r], np.ones(m), o], axis=1))[0]
                alone[r] = c @ (heard[r] - Fd[r, r])
                a[r] = c @ (heard[r] - Fd[r, :C].sum(axis=0) - Fu[r, C:].sum(axis=0))
                B[r] = (Fu[r, :C] - Fd[r, :C]) @ c
                B[r, r] = 0.0
                for q in (0, 1, 2):
                    cM[q][r] = c @ M[dom][q]
            out[dom] = dict(plain=heard @ cp, line=0.5 * (1 + cp @ f(tq[1])), cpM={q: cp @ M[dom][q] for q in (0, 1, 2)}, alone=alone, a=a, B=B, cM=cM)
        return out
    def rounds(acc, up, noise):                                      # noise: (draws, cells) error of each cell's share
        sh = acc["a"] - acc["B"].sum(axis=1) * 0.5 + noise
        est = sh > 0.5
        for _ in range(2):
            est = (acc["a"][None] - est.astype(float) @ acc["B"].T + noise) > 0.5
        return est != up[None]
    listeners = ("plain", "knows, cell alone", "others at one half", "two rounds", "told all the others")
    groups, order_ = {}, []
    def add(gname, Hu, Hd, bits, scored, norms, tq, keep=None):
        K, P, n = Hu.shape
        acc = account(Hu, Hd, bits, tq)
        A = tops(tq, n)
        up = ~bits
        sgn = np.where(up, 1.0, -1.0)
        nbar = norms.mean()
        if gname not in groups:
            groups[gname] = dict(cnt=0, miss={}, clean={}, A=A, n=n, rho=[])
            order_.append(gname)
        G = groups[gname]
        G["cnt"] += len(scored)
        G["rho"].append(N / nbar / w)
        z = rng.standard_normal((draws, len(bits)))
        for dom in acc:
            ac = acc[dom]
            for q in (0, 1, 2):
                unit = A[q] * (nbar / norms) / np.sqrt(N)            # a cell's heard noise in one sample, for sigma_1 = 1
                sd = unit * np.linalg.norm(ac["cM"][q], axis=1)
                sdp = unit * np.linalg.norm(ac["cpM"][q])
                margins = {"plain": sgn * (ac["plain"] - ac["line"]), "knows, cell alone": sgn * (ac["alone"] - 0.5),
                           "others at one half": sgn * (ac["a"] - 0.5 * ac["B"].sum(axis=1) - 0.5), "told all the others": 0.5 + 0 * sgn}
                for L in listeners:
                    key = (dom, q, L)
                    if L == "two rounds":
                        v = np.array([rounds(ac, up, s1 * sd[None] * z)[:, scored].mean(axis=0).sum() for s1 in grid])
                        c0 = rounds(ac, up, 0.0 * z[:1])[:, scored].sum()
                    else:
                        mg, s_ = margins[L][scored], (sdp if L == "plain" else sd)[scored]
                        v = np.array([ndtr(-mg / (s1 * s_)).sum() for s1 in grid])
                        c0 = (mg < 0).sum()
                    G["miss"][key] = G["miss"].get(key, 0.0) + v
                    G["clean"][key] = G["clean"].get(key, 0) + int(c0)
        if keep is not None:
            keep.update(acc=acc, A=A, up=up, norms=norms, scored=scored, nbar=nbar)
    for c in far:
        add(f"cells far apart (H159), strength {c['strength']}", c["Hu"], c["Hd"], c["bits"], np.arange(40), np.sum(1 / c["dP"], axis=1), quiet_far[c["strength"]],
            keep=c if (c["part"], c["seed"], c["order"], c["pattern"]) == (far[0]["part"], far[0]["seed"], far[0]["order"], "random bits") else None)
    for c in close:
        for i, (pn, bits) in enumerate(c["pats"].items()):
            if pn.startswith("random") or pn in ("empty", "full"):
                add(f"cells {c['a']:g} widths apart (H158), a read every 3 pulse lengths", c["Hu"], c["Hd"], bits, c["inner"], np.sum(1 / c["dP"], axis=1), quiet_close,
                    keep=c if (c["seed"] == 158 and pn == "random 1") else None)
    def at(v, cnt, target):                                          # sigma_1 where the misread share first reaches the target
        fr = v / cnt
        if fr[0] >= target:
            return np.nan
        i = np.argmax(fr >= target)
        if fr[i] < target:
            return np.inf
        return float(np.exp(np.interp(np.log(target), np.log(np.maximum(fr[i - 1:i + 1], 1e-300)), np.log(grid[i - 1:i + 1]))))
    fmt = lambda x: "    -  " if np.isnan(x) else (" > 300 " if np.isinf(x) else f"{x:6.2f} ")
    kinds = {0: "noise flat in the sound as it comes", 1: "noise flat in the sound summed once", 2: "noise flat in the sound summed twice"}
    summary = {}
    for gname in order_:
        G = groups[gname]
        A, rho = G["A"], float(np.mean(G["rho"]))
        print(f"{gname}: {G['cnt']} bits; a sample every {70.0 / (G['n'] - 1):g} time units; top of the quiet up-less-down answer: as it comes {A[0]:.4f}, summed once {A[1]:.4f}, summed twice {A[2]:.4f}; a listener is {rho:.0f} pulse widths away (by the mean of one over the distance)")
        print(f"    the answer at one listener for a clump of q = 1 (H157's law): {W * W * A[0] / (4 * np.pi * rho):.5f} of the hold; one sender's read pulse at the cell: {0.2 / N:.5f}")
        print("    misreads without noise (of the bits):  " + ";  ".join(f"{dom}: " + ", ".join(f"{L} {G['clean'][(dom, 0, L)]}" for L in listeners[:4]) for dom in ("as it comes", "summed twice")))
        for q in (0, 1, 2):
            print(f"    {kinds[q]}: sigma_1 at which 1 % (and 0.1 %) of the bits are misread")
            for dom in ("as it comes", "summed twice"):
                row = []
                for L in listeners:
                    v = G["miss"][(dom, q, L)]
                    s1, s01 = at(v, G["cnt"], 0.01), at(v, G["cnt"], 0.001)
                    summary[(gname, q, dom, L)] = s1
                    row.append(f"{L} {fmt(s1)}({fmt(s01).strip()})")
                print(f"        listening {dom:13s} " + ";  ".join(row))
            i1 = int(np.argmin(np.abs(grid - 1.0)))
            print(f"        at sigma_1 = {grid[i1]:.2f}, misread per cent: " + ";  ".join(f"{dom}: " + ", ".join(f"{L} {100 * G['miss'][(dom, q, L)][i1] / G['cnt']:.2f}" for L in listeners[:4]) for dom in ("as it comes", "summed twice")), flush=True)
    # the check: the 98 records themselves drawn, sample by sample, and gathered as the array gathers them
    g3 = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
    assert len(g3) == N
    print("check with the records themselves drawn (misread per cent of the scored cells; by the worked-out errors | from the records):")
    for c in [c for c in far + close if "acc" in c]:
        n = c["Hu"].shape[-1]
        delta = 7 * w / (n - 1)
        name = f"far apart, set {c['seed']}" if "part" in c else f"{c['a']:g} widths apart, set {c['seed']}"
        up, norms, scored = c["up"], c["norms"], c["scored"]
        start = c["tk"][:, None] + c["dP"]
        idx0 = np.rint((start - start.min()) / delta).astype(int)
        for q, dom in ((0, "as it comes"), (0, "summed twice"), (2, "as it comes"), (2, "summed twice")):
            ac = c["acc"][dom]
            m = ac["cM"][q].shape[1]
            sd1 = c["A"][q] * (c["nbar"] / norms) / np.sqrt(N) * np.linalg.norm(ac["cM"][q], axis=1)
            gkey = [k for k in summary if k[1] == q and k[2] == dom and k[3] == "two rounds" and (("far" in k[0]) == ("part" in c)) and (("part" in c and str(c.get("strength")) in k[0]) or ("part" not in c and f"cells {c['a']:g} " in k[0]))][0]
            s1 = summary[gkey]
            if not np.isfinite(s1):
                continue
            s1 = 1.5 * s1
            sig = s1 * c["A"][q] * c["nbar"] / N
            nd = 300
            noise = np.zeros((nd, len(up)))
            for d in range(nd):
                rec = rng.standard_normal((N, idx0.max() + m + 1)) * sig
                xi = rec[np.arange(N)[None, :, None], idx0[:, :, None] + np.arange(m)[None, None, :]].sum(axis=1) / norms[:, None]
                noise[d] = (ac["cM"][q] * xi).sum(axis=1)
            ind = s1 * sd1[None] * rng.standard_normal((4000, len(up)))
            al = lambda nz: 100 * ((np.where(up, 1.0, -1.0)[None] * (ac["alone"][None] + nz - 0.5)) < 0)[:, scored].mean()
            print(f"    {name}, {kinds[q]}, listening {dom}, sigma_1 = {s1:.2f}: size of the share's error (mean over cells) {s1 * sd1.mean():.4f} | {noise.std(axis=0).mean():.4f};  "
                  f"cell alone {al(ind):.2f} | {al(noise):.2f};  two rounds {100 * rounds(ac, up, ind)[:, scored].mean():.2f} | {100 * rounds(ac, up, noise)[:, scored].mean():.2f}", flush=True)
    if fine:                                                         # the same noise a second counted with samples twice as close
        fa, qa = older_reads_as_it_comes(parts=("B",), give=True)
        fb, qb = older_reads_as_it_comes(parts=("B",), give=True, rec=5, n_off=281)
        print("check with samples twice as close (H127's streams; the listener told all the others): sigma_1 for 1 %, noise flat as it comes / summed once / summed twice")
        for lab, ff, qq in (("a sample every 0.5", fa, qa), ("a sample every 0.25", fb, qb)):
            groups.clear(); order_.clear()
            for c in ff:
                add("x", c["Hu"], c["Hd"], c["bits"], np.arange(40), np.sum(1 / c["dP"], axis=1), qq[c["strength"]])
            G = groups["x"]
            print(f"    {lab}: " + ";  ".join(f"listening {dom}: " + " / ".join(f"{at(G['miss'][(dom, q, 'told all the others')], G['cnt'], 0.01):.2f}" for q in (0, 1, 2)) for dom in ("as it comes", "summed twice")), flush=True)


def thermal_noise_of_the_block(T=300.0, listeners=98):
    """H161: the block's own heat as noise in the listening (an estimate). H160 gave what the
    listeners stand as sigma_1, noise over a cell's answer at one listener. The least noise there
    can be is the block's own: its sound waves each hold kT, and a listener that measures the
    strain at its place measures theirs too. For one scalar wave (as everywhere from H98 on)
    each standing wave has a mean square strain kT / (C V) (half of kT is strain energy, C the
    modulus, V the block), and there are V w^2 dw / (2 pi^2 c^3) of them between w and w + dw,
    so the strain's noise has the spectrum kT w^2 / (2 pi^2 C c^3): it rises as the frequency
    squared, which is the kind H160 called flat in the sound summed once. The answer of a clump
    at a listener is q W^2 s'' / (4 pi rho) of the hold (H157), q = kappa V / width^3; the hold
    in strain, the time unit and the width follow from the grain as in H130. Taken from H160's
    run: the top of the quiet up-less-down answer summed once, 0.00884 a time unit at the reading
    strength 0.2 and 0.03443 at 0.3; a listener 64 pulse widths away; what two rounds stand of
    that noise: sigma_1 = 6.34 for 1 % misread and 4.33 for 0.1 % at 0.2, 4.61 and 2.84 at 0.3
    (cells far apart), 6.14 and 4.11 with cells 3 widths apart, 5.27 and 3.46 with 2 (a sample
    every half time unit). Material values as in H130 (some from memory, marked there).
    Predictions, written before the run, from arithmetic by hand. (1) Terfenol-D with B_k =
    0.1 T at 300 K, 98 listeners, one read at the strength 0.2: 1 % misread needs q between 0.5
    and 3, a clump 0.7 to 1.2 pulse widths across, about the largest H157 allows (q = 1.0 with
    cells 2 widths apart, 1.33 with 3, 1.78 with 4). (2) The q needed goes as the square root of
    B_k: about a third as much at 0.01 T. (3) At the strength 0.3 it is 2.5 to 4 times smaller.
    (4) One grain of the size that stands heat (H125, H130) is too faint by a factor between 200
    and 1000. (5) Galfenol needs a q 5 to 15 times smaller than Terfenol-D, and a clump of about
    the same size in pulse widths."""
    import scipy.constants as C
    gam = C.physical_constants["electron gyromag. ratio"][0]
    W, rho_w = 10.0, 64.0
    # two checks of the pieces: the count of standing waves, and the spectrum of a first difference of flat noise
    R = 60
    n_ = np.arange(1, R + 1)
    cnt = int((n_[:, None, None] ** 2 + n_[None, :, None] ** 2 + n_[None, None, :] ** 2 < R * R).sum())
    print(f"standing waves of a cube below a frequency: counted {cnt} (whole numbers under {R}), by the formula V w^3 / (6 pi^2 c^3) = pi R^3 / 6: {np.pi * R ** 3 / 6:.0f} (the count is lower by the waves on the walls)")
    rng = np.random.default_rng(161)
    x = np.diff(rng.standard_normal((400, 4097)), axis=1)             # unit samples, unit spacing
    hann = np.hanning(4096)                                           # without a window the ends leak into the low frequencies (first run: 1.109)
    sp = (np.abs(np.fft.rfft(x * hann[None], axis=1)) ** 2).mean(axis=0) / np.sum(hann ** 2)   # two-sided power a sample
    om = 2 * np.pi * np.arange(len(sp)) / 4096
    lo = (om > 0.02) & (om < 0.2)
    print(f"first difference of flat noise: power over w^2 at low frequency {np.mean(sp[lo] / om[lo] ** 2):.3f} of the samples' (1 expected): its spectrum a unit of w is sigma^2 dt w^2 / pi")
    tol = {0.2: (0.00884, 6.34, 4.33), 0.3: (0.03443, 4.61, 2.84)}
    close = {3: (6.14, 4.11), 2: (5.27, 3.46)}
    allowed = {2: 1.0, 3: 1.33, 4: 1.78}
    print(f"temperature {T:g} K, {listeners} listeners (H160's sigma_1 is for 98; it goes as the square root of the count)")
    print("material     B_k (T)   kappa   time unit (ps)   pulse width (um)   hold in strain   thermal strain in the answer's band (to w = 1.5 a time unit)   answer's top at a listener, q = 1, strength 0.2 (strain)   "
          "sigma_1 at q = 1 (0.2; 0.3)   q for 1 %, 0.1 % at 0.2   at 0.3   clump across (widths; um) for 1 % at 0.2, at 0.3   cells 3 widths apart: q for 1 %, 0.1 % (allowed 1.33)   2 apart (allowed 1.0)   "
          "one grain that stands heat: across (nm), q, too faint by (0.2)   reads or listeners more by")
    out = {}
    for name, lam, Ms, rho, c in (("Terfenol-D", 1000e-6, 1.0, 9250.0, 1800.0), ("Galfenol  ", 250e-6, 1.7, 7800.0, 2800.0)):
        for Bk in (0.1, 0.03, 0.01):
            K = Bk * Ms / (2 * C.mu_0)
            Cm = rho * c * c
            kappa = (1.5 * lam) ** 2 * Cm / K
            tu = 1 / (gam * Bk)
            width = c * W * tu
            hold = K / (1.5 * lam) / Cm                               # strain that lowers the hold by all of it
            sig_p = np.sqrt(C.k * T / (2 * np.pi * Cm * c ** 3 * 0.5 * tu)) * np.sqrt(98.0 / listeners)   # flat noise summed once, one sample (strain seconds), counted on 98 listeners
            band = np.sqrt(C.k * T * (1.5 / tu) ** 3 / (6 * np.pi ** 2 * Cm * c ** 3))
            s1 = {st: sig_p / (W * W / (4 * np.pi * rho_w) * hold * a1 * tu) for st, (a1, _, _) in tol.items()}
            q = {st: (s1[st] / t1, s1[st] / t01) for st, (_, t1, t01) in tol.items()}
            qc = {a: (s1[0.2] / t1, s1[0.2] / t01) for a, (t1, t01) in close.items()}
            side = (C.k * 300.0 * 553 / (0.1331 * 2 * K)) ** (1 / 3)
            qg = kappa * side ** 3 / width ** 3
            across = lambda q_: (q_ / kappa) ** (1 / 3)
            out[(name.strip(), Bk)] = (q[0.2][0], q[0.3][0], across(q[0.2][0]))
            print(f"{name}   {Bk:5.2f}   {kappa:6.3f}   {tu * 1e12:7.1f}          {width * 1e6:6.2f}             {hold:.2e}         {band:.2e}                                                      "
                  f"{W * W / (4 * np.pi * rho_w) * hold * 0.00282:.2e}                                                  {s1[0.2]:6.2f}; {s1[0.3]:5.2f}              {q[0.2][0]:.2f}, {q[0.2][1]:.2f}          {q[0.3][0]:.2f}, {q[0.3][1]:.2f}   "
                  f"{across(q[0.2][0]):.2f}; {across(q[0.2][0]) * width * 1e6:.2f}   {across(q[0.3][0]):.2f}; {across(q[0.3][0]) * width * 1e6:.2f}                    {qc[3][0]:.2f}, {qc[3][1]:.2f}                         {qc[2][0]:.2f}, {qc[2][1]:.2f}        "
                  f"{side * 1e9:5.0f}, {qg:.1e}, {q[0.2][0] / qg:.0f}                 {(q[0.2][0] / qg) ** 2:.1e}")
    a, b = out[("Terfenol-D", 0.1)], out[("Terfenol-D", 0.01)]
    g = out[("Galfenol", 0.1)]
    print(f"Terfenol-D: q needed at 0.01 T over that at 0.1 T: {b[0] / a[0]:.3f} (square root of 0.1: {np.sqrt(0.1):.3f}); strength 0.3 against 0.2: {a[0] / a[1]:.2f} times smaller; Galfenol against Terfenol-D at 0.1 T: q {a[0] / g[0]:.1f} times smaller, clump {g[2]:.2f} against {a[2]:.2f} widths")


def unlike_grains_against_the_heat(seeds=(162, 15), grains=3000, sizes=(1, 10, 100, 1000), clumps=4000, dt=0.05, rec=0.25, centre=400.0,
                                   strengths=(0.2, 0.3, 0.39), heard=(0.2, 0.3), windows=((-30.0, 40.0), (-20.0, 30.0)), T=300.0, listeners=98,
                                   alpha=0.1, check=False, pulse_grid=None):
    """H162: a clump of many unlike grains read against the block's heat. H161 took a cell's clump
    as one grain of strength q (q = kappa V / width^3, H157) and found that 1 % misread against
    the heat needs q = 1.04 for Terfenol-D at B_k = 0.1 T (0.57 at 0.03 T, 0.33 at 0.01 T) with 98
    listeners. A real clump is many grains that differ: in their hold k (a bell curve, 1 on
    average, spread 2, 5 and 10 % as in H126), in the tilt of their easy axis (5 and 15 degrees,
    a bell curve in each of the two directions across the axis) and in size (the diameter spread
    as a bell curve in its logarithm, 10 and 30 %). Each grain is the arrow of H119 in the steady
    field 0.3 at 45 degrees, its hold (k - e) along its own axis n lowered by the read's strain
    e (H120, H126); it answers with the change of (m.n)^2 (the same coupling both ways), and a
    clump of total strength q answers with q times the volume-weighted sum of its grains'
    answers. The grains do not act on each other, so a sample of distinct grains is followed
    once (up and down, at each strength) and clumps of N grains are formed by summing N of them
    drawn from the sample. One read on a quiet block at the strength 0.2 or 0.3 (H123's pulse,
    10 time units wide), heard on the window of H159 with a sample every half time unit; the
    noise is the block's heat, flat in the sound summed once (H161), at one listener
    sqrt(kT / (2 pi C c^3 dt)) in strain seconds a sample, 98 listeners, Terfenol-D as in H161.
    Three listeners, each fitting the sound as it comes (second rate of change) or summed twice,
    with a level and a slope: the plain one (the quiet answer of the one grain of hold 1, the
    line halfway to the quiet down grain's share, H123), the one who knows the clump only on
    average (the template is the mean grain of the spread, up less down; share 1 up, 0 down,
    the line at one half), and the one who knows this clump exactly (its own up-less-down
    answer). For each the q at which 1 % (and 0.1 %) of the bits are misread, half of them
    written, over the clumps drawn; and set against one grain of hold 1 with the same q. The
    misread at a given q is a sum of tail areas (a fit is linear in what is heard, H160).
    Also counted: grains turned by the read itself at 0.2, 0.3 and 0.39 (H158's worst lowering
    in a stream of close cells), over the sample.
    Predictions, written before the run, by hand (the up grain's dip at 0.2, 0.3, 0.35 from
    H123 read as a function of the hold's distance to the slow threshold, k - e - 0.6; a
    10-wide pulse taken to need about 1.12 times the slow lowering to turn a grain, from H123
    and H158 where 0.39 to 0.42 turned none):
    (1) Checks: the one grain of hold 1 gives H123's dips (-0.0720 up, -0.0135 down at 0.2;
    -0.1775, -0.0239 at 0.3) and H160's tops of the quiet up-less-down answer (0.00282, 0.00884,
    0.0587 at 0.2; 0.0148, 0.0344, 0.156 at 0.3) within 1 %. Its q for 1 % misread on a quiet
    block, knowing listener, summed twice, Terfenol-D at 0.1 T: between 0.6 and 1.6 (H161 has
    1.04 for streams and two rounds); the plain listener needs 1.1 to 1.6 times the knowing one.
    (2) The answers spread widely: one grain's answer (projected on the mean template) has a
    relative spread of 0.15 to 0.35 at holds 2 %, 0.4 to 0.9 at 5 %, and over 1 at 10 % at the
    strength 0.2; the mean grain answers more than the grain of hold 1 (the answer is convex in
    the hold), by 2 to 8 % at 2 % and 8 to 25 % at 5 %. Tilt costs little: 5 degrees moves the
    mean by under 2 % (45 degrees is the bottom of the turning curve), 15 degrees by under 10 %.
    (3) Listener who knows the clump exactly: no cost; for N = 100 and 1000 the q needed is 0.75
    to 1.02 of the one grain's at 2 and 5 % (and tilts), lower at 10 %.
    (4) Listener who knows it only on average: a single unlike grain (N = 1) cannot be read to 1 %
    at any q for holds 5 % and 10 % (over 1 % of grains answer under half the mean); for N = 10
    at 5 % it needs 1.2 to 3 times the one grain's q; for N = 100 within 1.3 times; for N =
    1000 within 1.05 of the exact listener. At 2 % N = 10 is within 1.3 times.
    (5) The plain listener behaves like the one who knows on average for N >= 100 (within 15 %),
    being limited by the written cells, whose answer the spread hardly changes.
    (6) Listening as it comes loses more to the spread than listening summed twice (the grains'
    ringing differs in frequency and does not add up in step): the exact listener's ratio at
    N = 1000, 5 %, is higher as it comes than summed twice.
    (7) Turned by one read (of the sample, both seeds): at 0.2 none at holds 2 and 5 % and
    0.5 to 3 % at 10 %; at 0.3 none at 2 %, 0.1 to 2 % at 5 %, 4 to 15 % at 10 %; at 0.39 0.1 to
    2 % at 2 %, 8 to 30 % at 5 %, 20 to 45 % at 10 %; no written grain turned back anywhere;
    tilts alone turn none at 0.2 and 0.3. Size spread changes none of the counts (it only
    weighs the answers) and raises the on-average listener's cost at N = 10 by under 30 % at
    sizes 30 %.
    check=True: the first `grains` grains of the first seed followed again with the time step
    halved and with the read 300 time units later (longer settling), compared grain by grain.
    After the run (two sets of 3000): the grain of hold 1 needs q = 0.99 (1 %) knowing and 1.00
    plain (summed twice, 0.2). At 0.2 summed twice, N >= 100, the q needed is 0.99, 0.94, 0.75 of
    one grain's at holds 2, 5, 10 % (10 %: the grains the read turns counted in; 0.79 to 0.80 with
    them left out), 1.02 and 1.17 at tilts 5 and 15 degrees, the same within 0.01 for the listener
    who knows only the mean at holds 2 and 5 % and the tilts (at 10 % 0.79 against 0.76 at N = 100);
    all for this fit, on a quiet block, the spread in K alone; at N = 10 1.00 to 1.04 (holds 5 %). One grain's
    answer spreads 0.12, 0.32, 0.86 (less than foretold); the mean grain answers 1.01 and 1.06
    times the grain of hold 1 (less than foretold); tilts cost more than foretold. As it comes at
    0.3 the exact listener pays 1.17 to 1.20 and the plain one 3.4 to 4.1 (seen after the run:
    the near-threshold grains' fast part does not add in step). Turned at 0.2: 0 of 6000 at 5 %,
    1.7 to 2.0 % at 10 %; at 0.3: 1 % at 5 %, 12 % at 10 %; at 0.39: 5 to 6 % at 2 % (foretold
    0.1 to 2 %), 25 % at 5 %, 37 % at 10 %; none written turned back. The firmest grain turned
    has the hold 0.788, 0.883, 0.968: the 10-wide pulse needs about 1.06 times the slow lowering.
    The checks against H123/H160 differ by 3 to 5 % because the older code laid the pulse as
    straight lines 2 time units apart (pulse_grid=2.0 gives H160's tops exactly) and took the
    rest earlier (a constant level, which no fit sees)."""
    from scipy.special import ndtr
    import scipy.constants as Cst
    W, rho_w = 10.0, 64.0
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    s45, c45 = np.sin(np.pi / 4), np.cos(np.pi / 4)
    dyn = {"one grain of hold 1": (0.0, 0.0), "holds 2 %": (0.02, 0.0), "holds 5 % (H126)": (0.05, 0.0), "holds 10 %": (0.10, 0.0),
           "axes tilted 5 degrees": (0.0, 5.0), "axes tilted 15 degrees": (0.0, 15.0), "holds 5 %, tilts 5 degrees": (0.05, 5.0)}
    cases = [(name, name, 0.0) for name in dyn if name != "one grain of hold 1"] + \
            [("holds 5 %, tilts 5, sizes 10 %", "holds 5 %, tilts 5 degrees", 0.10), ("holds 5 %, tilts 5, sizes 30 %", "holds 5 %, tilts 5 degrees", 0.30),
             ("holds 10 %, turned ones left out", "holds 10 %", 0.0)]      # the grains this read turns taken out of the sample (added after the first check run)

    def draw(seed, M):
        ks, ns, names = [], [], []
        for j, (name, (hs, tilt)) in enumerate(dyn.items()):
            m_ = 1 if name == "one grain of hold 1" else M
            k = 1.0 + hs * np.random.default_rng([seed, j, 0]).standard_normal(m_)
            t = np.radians(tilt) * np.random.default_rng([seed, j, 1]).standard_normal((m_, 2))
            n = np.stack([t[:, 0], t[:, 1], np.ones(m_)], axis=1)
            ks.append(k); ns.append(n / np.linalg.norm(n, axis=1)[:, None]); names += [name] * m_
        return np.concatenate(ks), np.concatenate(ns), np.array(names)

    def follow(k, n, dt_, centre_, w0, w1):
        """every grain, up and down, at every strength; (m.n)^2 less its rest on the window"""
        G = len(k)
        S = len(strengths)
        kk = np.tile(k, 2 * S)
        nx, ny, nz = (np.tile(n[:, i], 2 * S) for i in range(3))
        sg = np.tile(np.repeat([1.0, -1.0], G), S)
        amp = np.repeat(np.asarray(strengths, float), 2 * G)
        mx, my, mz = sg * nx + 1e-3, sg * ny, sg * nz
        nm = np.sqrt(mx * mx + my * my + mz * mz); mx, my, mz = mx / nm, my / nm, mz / nm
        a2 = 1.0 + alpha * alpha
        def rhs(mx, my, mz, tau):
            hb = 0.3 * min(tau / 50.0, 1.0)
            if tau <= centre_ - 100.0:
                e = 0.0
            elif pulse_grid:                                         # the pulse as the older code laid it: straight lines between points pulse_grid apart
                x = (tau - centre_) / pulse_grid
                f = x - np.floor(x)
                e = amp * ((1 - f) * shape(np.floor(x) * pulse_grid / W) + f * shape((np.floor(x) + 1) * pulse_grid / W))
            else:
                e = amp * shape((tau - centre_) / W)
            a = (kk - e) * (mx * nx + my * ny + mz * nz)
            hx, hy, hz = hb * s45 + a * nx, a * ny, -hb * c45 + a * nz
            cx, cy, cz = my * hz - mz * hy, mz * hx - mx * hz, mx * hy - my * hx
            return (-(cx + alpha * (my * cz - mz * cy)) / a2, -(cy + alpha * (mz * cx - mx * cz)) / a2, -(cz + alpha * (mx * cy - my * cx)) / a2)
        steps = int(round((centre_ + 100.0) / dt_))
        i_rest = int(round((centre_ - 100.0) / dt_))
        i0, every = int(round((centre_ + w0) / dt_)), int(round(rec / dt_))
        nrec = int(round((w1 - w0) / rec)) + 1
        out = np.zeros((2 * S * G, nrec))
        rest = pre = None
        j = 0
        for i in range(steps + 1):
            tau = i * dt_
            if i == i_rest:
                mn = mx * nx + my * ny + mz * nz
                rest, pre = mn * mn, np.sign(mn)
            if i >= i0 and (i - i0) % every == 0 and j < nrec:
                mn = mx * nx + my * ny + mz * nz
                out[:, j] = mn * mn - rest
                j += 1
            if i == steps:
                break
            k1 = rhs(mx, my, mz, tau)
            k2 = rhs(mx + dt_ / 2 * k1[0], my + dt_ / 2 * k1[1], mz + dt_ / 2 * k1[2], tau + dt_ / 2)
            k3 = rhs(mx + dt_ / 2 * k2[0], my + dt_ / 2 * k2[1], mz + dt_ / 2 * k2[2], tau + dt_ / 2)
            k4 = rhs(mx + dt_ * k3[0], my + dt_ * k3[1], mz + dt_ * k3[2], tau + dt_)
            mx = mx + dt_ / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
            my = my + dt_ / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
            mz = mz + dt_ / 6 * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2])
            nm = np.sqrt(mx * mx + my * my + mz * mz); mx, my, mz = mx / nm, my / nm, mz / nm
        post = np.sign(mx * nx + my * ny + mz * nz)
        rs = lambda A: A.reshape(S, 2, G, *A.shape[1:])
        return rs(out), rs(pre != sg), rs(post != sg)               # traces; turned by the field alone; turned at the end

    def maps(n, dtau):                                               # flat noise in the sound summed once, carried into each fit (H160)
        e = np.eye(n)
        Dm = np.eye(n - 1)[1:] - np.eye(n - 1)[:-1]
        return {"as it comes": (lambda A: (A[..., 2:] - 2 * A[..., 1:-1] + A[..., :-2]) / dtau ** 2, Dm / dtau),
                "summed twice": (lambda A: A, dtau * np.tril(np.ones((n, n - 1)), -1))}

    def coef(t):                                                     # first row of the pseudo-inverse of [t, 1, slope], row by row
        m = t.shape[-1]
        B = np.stack([np.ones(m), np.linspace(-1, 1, m)], axis=1)
        tp = t - (t @ np.linalg.pinv(B).T) @ B.T
        return tp / np.sum(tp * tp, axis=-1, keepdims=True)

    def qfor(r, target):                                             # q (in units of the noise) at which the mean misread reaches the target
        r = np.ravel(r)
        floor = np.mean(r < 0) + 0.5 * np.mean(r == 0)
        if floor >= target:
            return np.inf
        lo, hi = 1e-4, 1e7
        for _ in range(80):
            mid = np.sqrt(lo * hi)
            if np.mean(ndtr(-mid * r)) > target:
                lo = mid
            else:
                hi = mid
        return np.sqrt(lo * hi)

    gam = Cst.physical_constants["electron gyromag. ratio"][0]
    def sigma_h(Bk, dtau):                                           # heat noise a sample in the gathered record, in the clump's answer summed once at q = 1 (H161)
        lam, Ms, rho, c = 1000e-6, 1.0, 9250.0, 1800.0               # Terfenol-D as in H130/H161
        K = Bk * Ms / (2 * Cst.mu_0)
        Cm = rho * c * c
        tu = 1 / (gam * Bk)
        hold = K / (1.5 * lam) / Cm
        sig_p = np.sqrt(Cst.k * T / (2 * np.pi * Cm * c ** 3 * dtau * tu))
        return sig_p / (hold * W * W / (4 * np.pi * rho_w) * tu) / np.sqrt(listeners), (1.5 * lam) ** 2 * Cm / K

    listeners_ = ("exactly", "on average", "plain")
    def judge(U, D, v, u0, d0, dtau, sizes_, rng):
        """q needed (per unit noise) for each listener, way of listening, N and target"""
        n = U.shape[1]
        mp = maps(n, dtau)
        M = len(v)
        ubar, dbar = v @ U / v.sum(), v @ D / v.sum()
        res, extra = {}, {}
        Ws = {}
        for N in sizes_:
            if N == 1:
                Ws[N] = None
            else:
                idx = rng.integers(0, M, (clumps, N))
                f = v[idx] / v[idx].sum(axis=1, keepdims=True)
                Wn = np.zeros((clumps, M))
                np.add.at(Wn, (np.repeat(np.arange(clumps), N), idx.ravel()), f.ravel())
                Ws[N] = Wn
        for dom, (F, Mm) in mp.items():
            c0 = coef(F(u0 - d0))
            cbar = coef(F(ubar - dbar))
            cp = coef(F(u0))
            line = 0.5 * (1 + cp @ F(d0))
            sb, sp = np.linalg.norm(cbar @ Mm), np.linalg.norm(cp @ Mm)
            proj = (F(U - D) @ c0)                                     # each grain's answer measured on the template of hold 1
            extra[dom] = (float(c0 @ F(ubar - dbar)), float(np.std(proj * v / v.mean()) / np.mean(proj * v / v.mean())), float(np.max(proj)), float(np.min(proj)))
            ref0 = np.linalg.norm(c0 @ Mm)
            res[(dom, "one grain of hold 1", "exactly")] = {t: qfor(np.full(2, 0.5 / ref0), t) for t in (0.01, 0.001)}
            res[(dom, "one grain of hold 1", "plain")] = {t: qfor(np.array([cp @ F(u0) - line, line - cp @ F(d0)]) / sp, t) for t in (0.01, 0.001)}
            for N in sizes_:
                uC, dC = (U, D) if Ws[N] is None else (Ws[N] @ U, Ws[N] @ D)
                FuC, FdC = F(uC), F(dC)
                cx = coef(FuC - FdC)
                sx = np.linalg.norm(cx @ Mm, axis=1)
                r = {"exactly": np.concatenate([0.5 / sx, 0.5 / sx]),
                     "on average": np.concatenate([(FuC - F(dbar)) @ cbar - 0.5, 0.5 - (FdC - F(dbar)) @ cbar]) / sb,
                     "plain": np.concatenate([FuC @ cp - line, line - FdC @ cp]) / sp}
                for L in listeners_:
                    res[(dom, N, L)] = {t: qfor(r[L], t) for t in (0.01, 0.001)}
                sh = (FuC - F(dbar)) @ cbar
                extra[(dom, N)] = (float(np.min(sh)), float(np.percentile(sh, 1)), float(np.mean(sx) * ref0 ** -1))
        return res, extra, Ws

    fmt = lambda x: "  never" if not np.isfinite(x) else f"{x:7.3f}"
    sh01, kap = sigma_h(0.1, 0.5)
    print(f"Terfenol-D at B_k = 0.1 T, {T:g} K, {listeners} listeners: heat noise a sample (every 0.5 time units) in the gathered record, "
          f"in the answer summed once of a clump of q = 1: {sh01:.5f} a time unit; kappa {kap:.3f}")
    summary = {}
    seed_list = seeds[:1] if check else seeds
    for seed in seed_list:
        k, n, names = draw(seed, grains)
        w0 = min(a for a, _ in windows); w1 = max(b for _, b in windows)
        runs = [("base", dt, centre)] + ([("time step halved", dt / 2, centre), ("read 300 later", dt, centre + 300.0)] if check else [])
        got = {}
        for lab, dt_, cen in runs:
            got[lab] = follow(k, n, dt_, cen, w0, w1)
        tr, pre, post = got["base"]
        nom = names == "one grain of hold 1"
        print(f"\nset {seed}: {grains} grains drawn for each spread; time step {dt}, a recorded sample every {rec}, the read at {centre:g} time units")
        si = {s: i for i, s in enumerate(strengths)}
        for s in strengths:
            u0, d0 = tr[si[s], 0, nom][0], tr[si[s], 1, nom][0]
            dd = u0 - d0
            print(f"  one grain of hold 1, strength {s}: dip of m_z^2 up {u0.min():+.4f}, down {d0.min():+.4f}; top of the up-less-down answer (a sample every 0.5): "
                  f"as it comes {np.abs(np.diff(dd[::2], 2)).max() / 0.25:.5f}, summed once {np.abs(np.diff(dd[::2])).max() / 0.5:.5f}, summed twice {np.abs(dd).max():.4f}; "
                  f"turned by the read: up {int(post[si[s], 0, nom][0])}, down {int(post[si[s], 1, nom][0])}")
        print("  grains turned (of the sample): by the steady field alone before the read (up / down);  by the read at each strength: up grains, written grains, "
              "and by H126's slow rule (k - e < 0.6); the firmest grain turned (its hold)")
        for name in dyn:
            if name == "one grain of hold 1":
                continue
            sel = names == name
            row = f"    {name:28s} field alone {int(pre[0, 0, sel].sum())} / {int(pre[0, 1, sel].sum())};  "
            for s in strengths:
                tu_ = post[si[s], 0, sel] & ~pre[si[s], 0, sel]
                td_ = post[si[s], 1, sel] & ~pre[si[s], 1, sel]
                firm = f"{k[sel][tu_].max():.3f}" if tu_.any() else "-"
                row += f"at {s}: {int(tu_.sum())}, {int(td_.sum())} (rule {int((k[sel] - s < 0.6).sum())}; firmest {firm});  "
                summary[f"set {seed}, {name}, turned at {s} of {grains}"] = int(tu_.sum())
            print(row)
        # where the spread of the answers comes from: each grain's answer (summed twice, on the template of hold 1, window and spacing of H159)
        # fitted against its hold and its axis's tilt in the field's plane (tx) and across it (ty)
        a_, b_ = int(round((windows[0][0] - w0) / rec)), int(round((windows[0][1] - w0) / rec)) + 1
        th = int(round(0.5 / rec))
        tx, ty = np.degrees(n[:, 0] / n[:, 2]), np.degrees(n[:, 1] / n[:, 2])
        for s in heard:
            i = si[s]
            D_ = (tr[i, 0] - tr[i, 1])[:, a_:b_:th]
            c0 = coef(D_[nom][0])
            proj = D_ @ c0
            print(f"  strength {s}: one grain's answer on the template of hold 1 (summed twice), fitted by least squares over the grains the read left as they were")
            for name, (hs, tilt) in dyn.items():
                if name == "one grain of hold 1":
                    continue
                sel = (names == name) & ~post[i, 0] & ~pre[i, 0]
                if hs > 0 and tilt == 0:
                    X = np.stack([np.ones(sel.sum()), k[sel] - 1, (k[sel] - 1) ** 2], axis=1)
                    cf = np.linalg.lstsq(X, proj[sel], rcond=None)[0]
                    print(f"    {name:28s} 1 {cf[0]:+.3f} + {cf[1]:+.2f} (k - 1) + {cf[2]:+.1f} (k - 1)^2   (mean {proj[sel].mean():.3f})")
                elif tilt > 0 and hs == 0:
                    X = np.stack([np.ones(sel.sum()), tx[sel], tx[sel] ** 2, ty[sel] ** 2], axis=1)
                    cf = np.linalg.lstsq(X, proj[sel], rcond=None)[0]
                    print(f"    {name:28s} {cf[0]:+.3f} {cf[1]:+.4f} tx {cf[2]:+.5f} tx^2 {cf[3]:+.5f} ty^2 (degrees; mean {proj[sel].mean():.3f})")
            # a direct check, by statics: the up grain's lean (change of cos^2 of its angle) when the hold is lowered by s, in the field's plane,
            # for the field at 135 degrees from the axis (as here) and turned by -15 to +15 degrees, and for holds 0.9 to 1.1
            def lean(k_, ph):
                out_ = []
                for e_ in (0.0, s):
                    t_ = 0.0
                    for _ in range(200):
                        g_ = (k_ - e_) * np.sin(t_) * np.cos(t_) + 0.3 * np.sin(t_ - ph)
                        h_ = (k_ - e_) * np.cos(2 * t_) + 0.3 * np.cos(t_ - ph)
                        t_ -= g_ / h_
                    out_.append(np.cos(t_) ** 2)
                return out_[0] - out_[1]
            ref_ = lean(1.0, np.radians(135))
            print("    statics, lean over that of hold 1 at 135 degrees: field turned by " + ", ".join(f"{d_:+d} {lean(1.0, np.radians(135 + d_)) / ref_:.3f}" for d_ in (-15, -5, 5, 15))
                  + ";  holds " + ", ".join(f"{k_:.2f} {lean(k_, np.radians(135)) / ref_:.3f}" for k_ in (0.9, 0.95, 1.05, 1.1)))
        if check:
            print("  the same grains with the time step halved and with the read 300 time units later: largest difference of an up-less-down answer "
                  "over the one grain's top (summed twice; as it comes, a sample every 0.5), and turned counts at each strength")
            for lab in runs[1:]:
                tr2, pre2, post2 = got[lab[0]]
                for s in heard:
                    i = si[s]
                    D1, D2 = tr[i, 0] - tr[i, 1], tr2[i, 0] - tr2[i, 1]
                    a2 = lambda A: np.diff(A[:, ::2], 2, axis=1) / 0.25
                    ref = D1[nom][0]
                    keep = ~(post[i, 0] | post2[i, 0])
                    print(f"    {lab[0]:18s} strength {s}: summed twice {np.abs(D1 - D2)[keep].max() / np.abs(ref).max():.1e}, as it comes "
                          f"{np.abs(a2(D1) - a2(D2))[keep].max() / np.abs(a2(ref[None])).max():.1e} (grains that turned in neither left out: {int((~keep).sum())}); "
                          f"turned up grains {int(post[i, 0].sum())} against {int(post2[i, 0].sum())}")
        for s in heard:
            i = si[s]
            for (w0_, w1_) in windows:
                a_, b_ = int(round((w0_ - w0) / rec)), int(round((w1_ - w0) / rec)) + 1
                for spacing in (0.5, 0.25):
                    th = int(round(spacing / rec))
                    if (w0_, w1_) != windows[0] and spacing != 0.5:
                        continue
                    for lab in runs:
                        if lab[0] != "base" and ((w0_, w1_) != windows[0] or spacing != 0.5):
                            continue
                        trx, prex, postx = got[lab[0]]
                        sl = lambda A: A[..., a_:b_][..., ::th]
                        u0, d0 = sl(trx[i, 0, nom][0]), sl(trx[i, 1, nom][0])
                        shh, _ = sigma_h(0.1, spacing)
                        print(f"\n  set {seed}, strength {s}, window {w0_:g} to {w1_:g}, a sample every {spacing}" + (f", {lab[0]}" if lab[0] != "base" else "")
                              + ": q for 1 % misread (0.1 % in brackets), Terfenol-D 0.1 T; and over the one grain of hold 1 for the same listener")
                        rng = np.random.default_rng([seed, 7])
                        first = True
                        for cname, dname, ssd in cases:
                            sel = (names == dname) & ~prex[i, 0] & ~prex[i, 1]
                            if "turned ones left out" in cname:
                                sel &= ~postx[i, 0]
                            v = np.exp(3 * ssd * np.random.default_rng([seed, 99]).standard_normal(sel.sum()))
                            res, extra, Ws = judge(sl(trx[i, 0, sel]), sl(trx[i, 1, sel]), v, u0, d0, spacing, sizes, rng)
                            if first:
                                for dom in ("summed twice", "as it comes"):
                                    print(f"    one grain of hold 1, listening {dom}: knowing {fmt(shh * res[(dom, 'one grain of hold 1', 'exactly')][0.01])} "
                                          f"({fmt(shh * res[(dom, 'one grain of hold 1', 'exactly')][0.001]).strip()});  plain {fmt(shh * res[(dom, 'one grain of hold 1', 'plain')][0.01])} "
                                          f"({fmt(shh * res[(dom, 'one grain of hold 1', 'plain')][0.001]).strip()})")
                                first = False
                            tu_ = postx[i, 0, sel]
                            anyt = "; clumps with a grain turned: " + ", ".join(
                                f"N={N} {(np.mean(tu_) if Ws[N] is None else np.mean(Ws[N] @ tu_.astype(float) > 0)):.4f}" for N in sizes)
                            for dom in ("summed twice", "as it comes"):
                                ex = extra[dom]
                                print(f"    {cname:30s} listening {dom:12s}: mean grain / grain of hold 1 {ex[0]:.3f}, relative spread of one grain's answer {ex[1]:.3f} "
                                      f"(largest {ex[2]:.2f}, smallest {ex[3]:+.2f})" + (anyt if dom == "summed twice" else ""))
                                for L in listeners_:
                                    ref = res[(dom, "one grain of hold 1", "exactly" if L != "plain" else "plain")]
                                    row = []
                                    for N in sizes:
                                        q1, q01 = res[(dom, N, L)][0.01], res[(dom, N, L)][0.001]
                                        row.append(f"N={N}: {fmt(shh * q1)} ({fmt(shh * q01).strip()}) x{fmt(q1 / ref[0.01]).strip()} ({fmt(q01 / ref[0.001]).strip()})")
                                        if spacing == 0.5 and (w0_, w1_) == windows[0] and lab[0] == "base":
                                            summary[f"set {seed}, {s}, {cname}, {dom}, {L}, N={N}: q 1 %, 0.1 %; ratio 1 %, 0.1 %"] = [
                                                round(float(shh * q1), 4), round(float(shh * q01), 4), round(float(q1 / ref[0.01]), 4), round(float(q01 / ref[0.001]), 4)]
                                    print(f"        {L:10s} " + ";  ".join(row))
                                print(f"        knowing on average, lowest share of an empty clump (and 1st percentile): " + ", ".join(
                                    f"N={N} {extra[(dom, N)][0]:+.2f} ({extra[(dom, N)][1]:+.2f})" for N in sizes)
                                      + ";  exact listener's noise over the one grain's: " + ", ".join(f"N={N} {extra[(dom, N)][2]:.3f}" for N in sizes), flush=True)
                            if spacing == 0.5 and (w0_, w1_) == windows[0] and lab[0] == "base":
                                for dom in ("summed twice", "as it comes"):
                                    summary[f"set {seed}, {s}, one grain of hold 1, {dom}: q knowing 1 %, 0.1 %; plain 1 %, 0.1 %"] = [
                                        round(float(shh * res[(dom, 'one grain of hold 1', L)][t]), 4) for L in ("exactly", "plain") for t in (0.01, 0.001)]
    return summary


def sensor_noise_against_heat(T=300.0, listeners=98, face_hears=2.6, face_at=0.70, n_theta=200000):
    """H164: the sensor's own noise against the block's heat (an estimate from fetched figures).
    H161 took the least noise a listener can have, the block's own heat, and found that a cell then
    needs a clump of q = 1.04 (Terfenol-D, B_k = 0.1 T) down to 0.33 (0.01 T) for 1 % misread with
    98 listeners; it left the sensor's own noise open. Here the noise floors of real sensors are
    looked up (sources and quoted figures below, in SENSORS) and set against the heat in the same
    quantity, at the sensor's own frequency and at the frequencies of a reading pulse.
    What a sensor measures, in H160's words. A clump's answer reaches a listener 64 pulse widths away
    (far beyond a wavelength) as an outgoing wave whose strain is e(t) ~ s''(t - r/c) (H157). In such
    a wave the velocity is -c e and the displacement is -c times the strain summed once in time. So
    strain, stress (pressure) and velocity are the sound as it comes; displacement is the sound summed
    once (H160 called it summed twice; its numbers are not touched, only the naming of the sensor);
    nothing common measures the sound summed twice in the far field. The heat in the scalar wave of
    H161 is flat in displacement (kT / (pi rho c^3) a hertz at a point), the kind H160 called flat in
    the sound summed once.
    A sensor of finite face averages the heat: for an isotropic field of plane waves a disc of radius
    a keeps the share F(ka) = (1/2) int_{-1}^{1} [2 J1(ka sin t) / (ka sin t)]^2 d(cos t) of the
    heat's power (2 / (ka)^2 when ka is large); the answer, coming nearly face on, is kept while the
    face is inside the first Fresnel zone. But a face that is to hear every cell of the block (seen
    from 64 widths, the block spans some +-38 degrees) must have a beam that wide: ka at most about
    2.6 (face_hears). Noise per sample and sigma_1 as in H161: a sample every half time unit, noise
    flat in the sensor's quantity at density n (one-sided, a hertz) has n^2 / (2 dt) in one sample;
    sigma_1 is that over the top of the quiet answer in the same quantity (strain: hold W^2/(4 pi 64)
    0.00282 at the strength 0.2; strain summed once: the same with 0.00884 times the time unit;
    displacement is c times that). What two rounds stand (H160, strength 0.2, 1 % and 0.1 %): noise
    flat as it comes, listening as it comes 7.44 and 4.64, summed twice 1.18 and 0.80; noise flat
    summed once, listening as it comes 5.42 and 3.64, summed twice 6.34 and 4.33. The band of the
    answer is taken as w = 0.2 to 1.5 a time unit with its middle at 1.0 (an estimate: H161 used
    1.5 as the top, the grain rings at 1.18).
    Predictions, written before the run, partly from arithmetic by hand (stated where so).
    (1) Check: the heat spectrum of H161 taken in sea water (the scalar wave is exact there) gives
    Mellen's level, 25 dB re 1 uPa^2/Hz at 100 kHz, within 1 dB (by hand 25.4 at 290 K).
    (2) Heat displacement at a point in the block is flat near 5 am/sqrt(Hz) for Terfenol-D (by
    hand 4.9) and 3 to 4 for Galfenol; the displacement sensors (vibrometer 50 fm/sqrt(Hz), optical
    interferometers 55 to 360) are 10^4 to 10^5 above it at every grain, so with them a cell needs a
    q 10^4 to 10^5 times H161's, far past what H157 allows; even a shot-noise-limited interferometer
    at 10 mW is at least 50 times above the heat.
    (3) At its own frequency: the piezoelectric acoustic-emission sensor is within a factor 10 of
    the heat averaged over its face, either side; the PVDF membrane is 10 to 100 times above heat;
    the silicon waveguide etalon (SWED) within a factor 3 of the heat at a point; the fibre Bragg
    gratings 10^3 to 10^5 above the heat at their kilohertz (heat strain falls as the frequency).
    (4) A face that hears the whole block (ka <= 2.6) lowers the heat it hears by less than a factor
    2 in amplitude.
    (5) No fetched sensor near the heat reaches the band of the 0.1 T grain (0.6 to 4 GHz); the only
    ones that reach it are displacement sensors.
    (6) The pressure sensors quoted as noise times area, scaled to a listener's face (a few um across
    at the 0.01 T grain): the polymer micro-ring within a factor 10 of the heat, the miniature
    piezoelectric transducer 10^4 to 10^6 above.
    (7) Pairing follows from the naming above: a displacement sensor's flat noise is flat summed
    once (both listenings about level), a strain, pressure or velocity sensor's is flat as it comes
    (listen as it comes).
    After the run: (1) holds (25.3 and 25.4 dB at 283 and 293 K). (2) holds for Terfenol-D (4.94
    am/sqrt(Hz); sensors 1.0e4 to 7.3e4 above, q 3300 to 76 000) and in the order for Galfenol, but
    Galfenol's heat is 2.77, not 3 to 4, and the 360 fm Michelson is 1.3e5 times its heat; the shot
    limit at 10 mW is 117 and 208 times above. (3) holds for the AE sensor by its velocity
    calibration (0.47 of the face's heat), the PVDF membrane (11 at a point, 57 over its face) and
    the fibre gratings (5000 to 16 000); the SWED is quieter than foretold, 0.26 of the heat at a
    point (refuted), and the AE sensor's pressure calibration gives 0.04, twelve times below its
    velocity calibration (the two calibrations disagree; not resolved). (4) holds: 1.73 (1.39 with
    ka = 2.0). (5) holds. (6) the miniature piezo holds (1.4e5 to 4.2e5); the micro-ring is 13.1
    times the heat for Terfenol-D and 7.4 for Galfenol at the 0.01 T grain with the middle of the
    band at w = 1.0, 1.34 and 0.75 with it at 0.32: half refuted, and the figure rests on the face
    assumed. Seen after the run, not foretold: the answer's top as it comes over summed once
    (0.00282 / 0.00884) says its weight lies near w = 0.32, not 1.0; with that middle the SWED
    reaches the 0.01 T band (90 MHz) and PVDF in part; the q's do not change.
    Revised after an independent check, the predictions left as written. (a) The
    band: the check computed the quiet answer's power spectrum (its tops come back as H160's to
    the digit): 10 / 25 / 50 / 75 / 90 % of the power lies below w = 0.19 / 0.28 / 0.44 / 0.61 /
    0.70 as it comes and 0.10 / 0.15 / 0.21 / 0.31 / 0.48 summed once, 0.1 % above w = 1. The
    assumed band 0.2 to 1.5 (middle 1.0) is dropped; a sensor's reach is now the share of the
    answer's power in its own kind inside the sensor's band (linear between those points), so the
    SWED reaches the 0.01 T grain, the PVDF membrane does not (it was "in part" in the note above),
    and the UHF-120 covers about 85 % of the 0.1 T grain's. (b) The face: its gain is weighted
    over the answer's spectrum (signal over noise as the root of the mean of 1/F), and a cell at
    the block's edge loses some of its own signal through the face; the heat q's with a face were
    overstated (0.60 for 1.04). Prediction (4) holds as worded; the gain it implies does not carry
    into the band. The face for the area-scaled sensors is now ka = 2.6 at w = face_at = 0.70.
    (c) The AE sensor's pressure-calibration row is dropped: the factor 12 between its two
    calibrations is water's rho c against the block's (10^4 V/(m/s) over 7.08e-3 V/Pa is
    1.41e6 Pa s/m), so it was not a second estimate. Its velocity figure is a lower bound on its
    noise (the 80 dB peak is at 75 kHz, the noise band 135 to 185 kHz). (d) Heat and sensor
    together are taken one way of listening at a time; a listener fitted to the mixed noise lies
    between the root-sum-square of each one's best and the better of the two ways."""
    import scipy.constants as C
    from scipy.special import j1
    gam = C.physical_constants["electron gyromag. ratio"][0]
    kT = C.k * T
    W, rho_w = 10.0, 64.0
    tol = {"as it comes": {"as it comes": (7.44, 4.64), "summed twice": (1.18, 0.80)},
           "summed once": {"as it comes": (5.42, 3.64), "summed twice": (6.34, 4.33)}}
    a_top = {"as it comes": 0.00282, "summed once": 0.00884}          # H160, strength 0.2, time units
    # Fetched figures (curl -A curl, 5 Dec 2026). Each: name, quantity, density (SI a sqrt(Hz), one-sided), frequency where
    # quoted (Hz), band (Hz), face (kind, size in m), note. Derived numbers are computed from the quoted ones just below.
    r15_v = 1.4e-6 / 10 ** (80 / 20) / np.sqrt(185e3 - 135e3)          # V rms in the band / (V per m/s) / sqrt(band)
    r15_p = 1.4e-6 / (10 ** (-63 / 20) * 10.0) / np.sqrt(185e3 - 135e3)  # V per ubar -> V per Pa (1 ubar = 0.1 Pa): a water figure, only printed
    pvdf_p = 200e-6 / 340e-3 * 1e6 / np.sqrt(100e6)                    # 200 uV rms over 100 MHz, 340 mV/MPa
    lam_l, P_l, eta_l = 1064e-9, 10e-3, 0.8                            # from memory: a shot-noise-limited Michelson
    shot = lam_l / (4 * np.pi) * np.sqrt(2 * C.h * C.c / lam_l / (eta_l * P_l))
    SENSORS = [
        ("piezo AE sensor R15a, 2/4/6 preamp (velocity; a lower bound)", "velocity", r15_v, 160e3, (50e3, 400e3), ("disc", 9.5e-3),
         "mistrasgroup.com/media/x52n03sc/model_r15a.pdf: 'Peak Sensitivity, Ref V/(m/s) ... 80 dB', 'Resonant Frequency, Ref V/(m/s) ... 75 kHz', "
         "'Operating Frequency Range ... 50-400 kHz', '19 mm OD'; cse.sc.edu/~adowney2/resources/data_sheets/mistras_2-4-6_Preampliflier_Product_Data_Sheet.pdf: "
         "noise rti '135k-185k ... 1.4 uV' (40 dB, with R15 sensor). The noise at 135-185 kHz divided by the peak sensitivity at 75 kHz: the true noise in velocity "
         "is higher (a lower bound). The face is the housing's (the element is smaller, size not given). Its pressure figure ('Ref V/ubar ... -63 dB') is a water "
         "figure: 80 dB ref V/(m/s) over it is water's rho c, so it is not a second estimate"),
        ("PVDF membrane hydrophone 0.4 mm (D1604)", "pressure", pvdf_p, 10e6, (0.1e6, 40e6), ("disc", 0.2e-3),
         "acoustics.co.uk/wp-content/uploads/2022/07/D1604-0.4mm-Differential-Membrane-hydrophone-TDS-V2-0722.pdf: 'approximately 200 uV rms over a 100 MHz bandwidth', "
         "'Mean sensitivity in the range 2 to 20 MHz 340 mV/MPa', '= 0.6 kPa', 'Hydrophone frequency band 0.1 MHz to 40 MHz' (in water)"),
        ("silicon waveguide etalon SWED-40 (optical)", "pressure", 12e-3, 88e6, (1e6, 230e6), ("disc", np.sqrt(220e-9 * 500e-9 / np.pi)),
         "arxiv.org/pdf/1902.04115 (Shnaiderman et al., Nature 585, 372, 2020): 'NEP ... SWED-40 ... 60 Pa (12 mPa/Hz1/2) ... over a 25 MHz bandwidth around the central "
         "frequency of 88 MHz', 'bandwidth reaching 230 MHz', sensing area 220 nm by 500 nm (in water); the low edge of its band is not given (1 MHz put in). Its Methods: the NEP was measured "
         "in 5-30 MHz against a needle hydrophone and carried to 88 MHz by the response ratio (~2.2), so it is the sensor's own noise; the water's heat at 88 MHz "
         "(16 mPa/sqrt(Hz) at a point, 11.6 face on with the chip as a rigid baffle) is not in it"),
        ("laser Doppler vibrometer Polytec UHF-120", "displacement", 50e-15, 600e6, (10e3, 1.2e9), ("disc", 0.5e-6),
         "asef.a-star.edu.sg/equipment/characterisation-laser-doppler-vibrometer-system-uhf-120-imre: 'Frequency range: 10 kHz to 1.2 GHz', 'Displacement resolution: 50 fm.Hz-0.5'; "
         "media.ivam.de/mikrotechnik-10/pdf/20_1620.pdf (Polytec 2010): 'fmax ~ 1,2 GHz', 'Amplitude resolution <2 pm'; spot about 1 um across, from memory"),
        ("stroboscopic optical sampling (repeated excitation only)", "displacement", 55e-15, 6e9, (25e6, 12e9), ("disc", 0.5e-6),
         "ncbi.nlm.nih.gov/pmc/articles/PMC8816924: 'noise floor of 55 fm/sqrt(Hz) for frequencies up to 12 GHz' (lock-in on a coherent, repeated drive; "
         "a single read is not repeated); spot from memory"),
        ("heterodyne Michelson to 10.4 GHz (as quoted there)", "displacement", 360e-15, 5e9, (10e6, 10.4e9), ("disc", 0.5e-6),
         "same page: 'a heterodyne Michelson interferometer ... out to 10.4 GHz with a noise floor of 360 fm/sqrt(Hz)'; spot from memory"),
        ("Michelson at the shot-noise limit, 10 mW, 1064 nm (derived)", "displacement", shot, 1e9, (1e3, 20e9), ("disc", 0.5e-6),
         "formula lambda/(4 pi) sqrt(2 h nu / (eta P)) from memory (a factor sqrt 2 uncertain); not a fetched figure"),
        ("slow-light fibre Bragg grating, 21 mm", "strain", 130e-15, 1.5e3, (1e2, 2e4), ("line", 21e-3),
         "PubMed 28504738 (Skolianos et al., Opt. Lett. 42, 2018, 2017): 'a strain resolution as low as 130 fe/sqrt(Hz) ... at 1.5 kHz', grating 21 mm; 'limited by the extremely low thermodynamic "
         "phase fluctuations of the fiber': the fibre's own heat at kHz, not to be carried to MHz-GHz"),
        ("fibre Bragg grating resonator (Gagliardi 2010)", "strain", 1e-13, 1e3, (1e2, 1e4), ("line", 2e-2),
         "PubMed abstract of Science 330, 1081 (2010): 'strain measurements at the 10(-13) e Hz(-1/2) level'; earlier fibre sensors '10(-9) and 10(-6)'; "
         "'approaching detection limits set by thermodynamic phase fluctuations in the fiber' (the fibre's own heat at kHz); "
         "its frequency (about 1 kHz) and grating length (about 2 cm) from memory"),
        ("capacitive sensor PI D-100 with E-509", "displacement", 0.02e-9, 1e2, (0.0, 3e3), ("disc", 5e-3),
         "physikinstrumente.com/en/products/sensors-components-accessories/d-050-d-100-capacitive-sensors-500200: 'effective noise factor ... 0.02 nm/sqrt(Hz)', "
         "'bandwidth of the electronics is up to 3 kHz'; plate radius 5 mm from memory"),
    ]
    PER_AREA = [   # noise times area, quoted in arxiv.org/pdf/1902.04115: 'reported to be 1.58x10-2 mPa x mm2/Hz1/2 for polymer micro-rings ... and 509 mPa x mm2/Hz1/2 for a miniaturised piezoelectric transducer for intravascular ultrasound imaging'
        ("polymer micro-ring (optical), noise x area", 1.58e-2 * 1e-3 * 1e-6),
        ("miniature piezo (intravascular), noise x area", 509e-3 * 1e-6),
        ("SWED-40, noise x area (12 mPa x 0.11 um^2)", 12e-3 * 220e-9 * 500e-9),
    ]
    mats = (("Terfenol-D", 1000e-6, 1.0, 9250.0, 1800.0), ("Galfenol", 250e-6, 1.7, 7800.0, 2800.0))

    # the share of the heat a face keeps
    th = np.linspace(0.0, np.pi, n_theta + 1)
    th_m, dth = 0.5 * (th[1:] + th[:-1]), np.pi / n_theta
    F_memo = {}
    def F_disc(ka):
        key = round(float(ka), 9)
        if key not in F_memo:
            F_memo[key] = F_disc_raw(key)
        return F_memo[key]
    def F_disc_raw(ka):
        x = ka * np.sin(th_m)
        g = np.where(x < 1e-8, 1.0, 2 * j1(np.maximum(x, 1e-300)) / np.maximum(x, 1e-300))
        return 0.5 * np.sum(g * g * np.sin(th_m)) * dth
    def F_line(kL):
        x = 0.5 * kL * np.cos(th_m)
        return 0.5 * np.sum(np.sinc(x / np.pi) ** 2 * np.sin(th_m)) * dth
    def F_face(face, k):
        return F_disc(k * face[1]) if face[0] == "disc" else F_line(k * face[1])

    print("=== checks ===")
    for TT in (283.0, 293.0):          # sea water 1025 kg/m^3, 1500 m/s (from memory)
        p2 = (1025.0 * 1500.0 ** 2) ** 2 * C.k * TT * (2 * np.pi * 1e5) ** 2 / (np.pi * 1025.0 * 1500.0 ** 2 * 1500.0 ** 3)
        print(f"H161's heat spectrum in sea water at {TT:.0f} K, 100 kHz: {10 * np.log10(p2 / 1e-12):.1f} dB re 1 uPa^2/Hz "
              f"(en.wikipedia.org/wiki/Underwater_acoustics: 'The thermal noise spectral level at 100 kHz is 25 dB re 1 uPa^2/Hz', after Mellen 1952; "
              f"the same as 4 pi rho kT f^2 / c: {10 * np.log10(4 * np.pi * 1025.0 * C.k * TT * 1e10 / 1500.0 / 1e-12):.1f})")
    for ka in (0.5, 1.0, 2.6, 5.0, 20.0, 80.0):
        print(f"share of the heat's power a disc keeps, ka = {ka:5.1f}: {F_disc(ka):.4f}   (2/(ka)^2 = {2 / ka ** 2:.4f})")
    for kL in (1.0, 10.0, 100.0, 1000.0):
        print(f"share a line keeps, kL = {kL:6.0f}: {F_line(kL):.4f}   (pi/(kL) = {np.pi / kL:.4f})")
    th_half = [np.degrees(np.arcsin(min(1.0, 1.616 / ka))) for ka in (2.0, 2.6, 4.0)]
    print(f"half-power half-angle of a disc's hearing (2 J1(x)/x)^2 = 1/2 at x = 1.616): ka = 2.0, 2.6, 4.0: {th_half[0]:.0f}, {th_half[1]:.0f}, {th_half[2]:.0f} degrees; "
          f"the block seen from 64 widths spans about {np.degrees(np.arctan(50 / 64)):.0f} degrees either side")
    F_h = F_disc(face_hears)
    print(f"a face that hears the whole block (ka = {face_hears}) keeps {F_h:.3f} of the heat's power: {1 / np.sqrt(F_h):.2f} times less in amplitude")
    print(f"shot-noise-limited Michelson (10 mW, 1064 nm, 0.8 of the light counted): {shot:.2e} m/sqrt(Hz)")
    print(f"the 2/4/6 preamp with the R15a: {r15_v:.2e} m/s/sqrt(Hz) by the velocity calibration (a lower bound), {r15_p:.2e} Pa/sqrt(Hz) by the pressure one; "
          f"the two sensitivities' ratio {10 ** 4 / (10 ** (-63 / 20) * 10):.3g} Pa s/m is water's rho c (1.5e6, from memory), not the block's {9250 * 1800:.3g}: the pressure figure is a water figure and is not used; "
          f"PVDF D1604: {pvdf_p:.3f} Pa/sqrt(Hz)")

    # the answer's power spectrum, as the independent check measured it on the quiet answer of H160 (tops 0.05871, 0.008836, 0.002817):
    # the w (a time unit) below which 10 / 25 / 50 / 75 / 90 % of the power lies; 0.1 % lies above w = 1. Linear between these points.
    SPEC = {"as it comes": ((0.0, 0.19, 0.28, 0.44, 0.61, 0.70, 1.0, 1.5), (0.0, 0.10, 0.25, 0.50, 0.75, 0.90, 0.999, 1.0)),
            "summed once": ((0.0, 0.10, 0.15, 0.21, 0.31, 0.48, 1.0, 1.5), (0.0, 0.10, 0.25, 0.50, 0.75, 0.90, 0.999, 1.0))}
    def share(kd, w_lo, w_hi):
        x, y = SPEC[kd]
        return float(np.interp(w_hi, x, y) - np.interp(w_lo, x, y))
    def face_gain(kd, ka_at, w_at, edge=False):
        # signal over noise of a face (ka = ka_at at w = w_at) against a point, for noise with an isotropic field, weighted over the answer's power:
        # sqrt( sum over the spectrum of share * D / F ), D = 1 for a cell straight ahead, (2 J1(x)/x)^2 with x = ka sin 38 deg for a cell at the edge
        x, y = SPEC[kd]
        wg = np.linspace(0.0, 1.5, 301)
        dens = np.diff(np.interp(wg, x, y))
        wm = 0.5 * (wg[1:] + wg[:-1])
        tot = 0.0
        for w_, d_ in zip(wm, dens):
            ka = ka_at * w_ / w_at
            D = 1.0
            if edge:
                xe = ka * np.sin(np.radians(38.0))
                D = (2 * j1(xe) / xe) ** 2 if xe > 1e-8 else 1.0
            tot += d_ * D / F_disc(ka)
        return np.sqrt(tot / np.sum(dens))
    print("\nthe answer's power by kind (from the check): as it comes 10-90 % at w = 0.19-0.70 (middle 0.44); summed once 0.10-0.48 (middle 0.21); 0.1 % above w = 1")
    for w_at in (1.0, 0.70, 0.48):
        print(f"a face with ka = {face_hears} at w = {w_at}: signal over heat (flat summed once) gained {face_gain('summed once', face_hears, w_at):.3f} for a cell straight ahead, "
              f"{face_gain('summed once', face_hears, w_at, edge=True):.3f} for one at the edge (38 deg); over noise flat as it comes {face_gain('as it comes', face_hears, w_at):.3f}, "
              f"{face_gain('as it comes', face_hears, w_at, edge=True):.3f}")
    xe = face_hears * np.sin(np.radians(38.0))
    D_e = (2 * j1(xe) / xe) ** 2
    print(f"at one frequency (ka = {face_hears}): a cell at the edge keeps {D_e:.3f} of its power, so its gain is {np.sqrt(D_e / F_h):.2f}, not {1 / np.sqrt(F_h):.2f}")
    print("accelerometers (not fetched) measure one rate of change beyond the sound as it comes; with flat noise they weigh the answer's high end, where it has little power")

    def heat(q, f, rho, c):            # one-sided density a hertz at a point, in the quantity q
        w = 2 * np.pi * f
        Se = kT * w * w / (np.pi * rho * c * c * c ** 3)          # strain
        return np.sqrt({"strain": Se, "pressure": (rho * c * c) ** 2 * Se, "velocity": c * c * Se, "displacement": c * c * Se / max(w * w, 1e-300)}[q])
    unit = {"strain": "/sqrt(Hz)", "pressure": "Pa/sqrt(Hz)", "velocity": "m/s/sqrt(Hz)", "displacement": "m/sqrt(Hz)"}
    kind = {"strain": "as it comes", "pressure": "as it comes", "velocity": "as it comes", "displacement": "summed once"}

    print(f"\n=== at the sensor's own frequency: its noise against the block's heat in the same quantity, {T:g} K ===")
    print("sensor   quantity (H160's kind)   frequency (Hz)   sensor's noise   Terfenol-D heat: at a point; over the face (share kept)   sensor over heat: point; face   Galfenol: point heat; sensor over face-heat")
    own = {}
    for name, q, n, f, (flo, fhi), face, src in SENSORS:
        row = []
        for mname, lam, Ms, rho, c in mats:
            hp = heat(q, f, rho, c)
            Fk = F_face(face, 2 * np.pi * f / c)
            row.append((hp, hp * np.sqrt(Fk), Fk))
        (h1, h1f, F1), (h2, h2f, F2) = row
        own[name] = (n / h1, n / h1f, n / h2f)
        print(f"{name:62s} {q:12s} ({kind[q]:11s})  {f:9.3g}   {n:.2e} {unit[q]:13s}   {h1:.2e}; {h1f:.2e} ({F1:.1e})   {n / h1:9.2e}; {n / h1f:9.2e}   {h2:.2e}; {n / h2f:9.2e}")

    print(f"\n=== at a reading pulse's frequencies: the q a cell needs for 1 % (0.1 %) misread, strength 0.2, two rounds, {listeners} listeners ===")
    print("reach = the share of the answer's power, in the sensor's own kind, inside the sensor's band ('reaches' 0.8 and up, 'in part' 0.2 to 0.8, 'no' under 0.2; "
          "a sensor that does not reach is shown as if its noise held there, in brackets). q from heat alone is H161's (point listener, listening summed twice). "
          "Heat and sensor together: each way of listening separately (root of the sum of squares of the two q's for that way), and the range a listener fitted "
          "to the mixed noise lies in (from the root-sum-square of each one's best to the better way)")
    g_face = face_gain("summed once", face_hears, face_at)
    g_face_edge = face_gain("summed once", face_hears, face_at, edge=True)
    print(f"the face for the heat column and the scaled rows: ka = {face_hears} at w = {face_at}; it gains {g_face:.3f} against the heat for a cell straight ahead, {g_face_edge:.3f} at the edge")
    res = {}
    for mname, lam, Ms, rho, c in mats:
        Cm = rho * c * c
        for Bk in (0.1, 0.03, 0.01):
            K = Bk * Ms / (2 * C.mu_0)
            tu = 1 / (gam * Bk)
            dt = 0.5 * tu
            hold = K / (1.5 * lam) / Cm
            width = c * W * tu
            amp = W * W / (4 * np.pi * rho_w) * hold                 # the answer at a listener per unit s'' (strain), q = 1
            w2f = lambda w_: w_ / (2 * np.pi * tu)                        # w a time unit -> hertz
            kf = face_at / tu / c                                          # wavenumber where the face has ka = face_hears
            gain = np.sqrt(98.0 / listeners)
            def q_ways(qty, n):                                            # q for 1 % and 0.1 %, each way of listening
                kd = kind[qty]
                if kd == "as it comes":
                    ne = n / {"strain": 1.0, "pressure": Cm, "velocity": c}[qty]
                    s1 = ne / np.sqrt(2 * dt) / (amp * a_top[kd]) * gain
                else:
                    ne = n / c                                             # displacement -> strain summed once
                    s1 = ne / np.sqrt(2 * dt) / (amp * a_top[kd] * tu) * gain
                return {way: (s1 / t1, s1 / t01) for way, (t1, t01) in tol[kd].items()}
            def best(qw):
                way = min(qw, key=lambda w_: qw[w_][0])
                return qw[way][0], qw[way][1], way
            hu = heat("displacement", w2f(1.0), rho, c)                    # flat: any frequency
            qhw = q_ways("displacement", hu)
            qh, qh01, _ = best(qhw)
            print(f"\n{mname}, B_k = {Bk} T: time unit {tu * 1e12:.0f} ps, pulse width {width * 1e6:.2f} um; the answer's power 10-90 %: as it comes "
                  f"{w2f(0.19) / 1e6:.0f}-{w2f(0.70) / 1e6:.0f} MHz, summed once {w2f(0.10) / 1e6:.0f}-{w2f(0.48) / 1e6:.0f} MHz; the face (ka = {face_hears} at w = {face_at}) "
                  f"{2 * face_hears / kf * 1e6:.2f} um across")
            print(f"   heat alone: displacement {hu:.2e} m/sqrt(Hz); q {qh:.2f} ({qh01:.2f}) listening summed twice, {qhw['as it comes'][0]:.2f} as it comes; "
                  f"with the face {qh / g_face:.2f} straight ahead, {qh / g_face_edge:.2f} at the edge; H157 allows 1.0 / 1.33 / 1.78 (cells 2 / 3 / 4 widths apart)")
            print("   sensor                                                          share, reach        its noise  best listening   q, sensor alone        with heat: as it comes; summed twice; fitted   sensor over heat (in q)")
            def row(name, qty, n, sh, reach):
                qsw = q_ways(qty, n)
                qs, qs01, how = best(qsw)
                both = {w_: np.sqrt(qhw[w_][0] ** 2 + qsw[w_][0] ** 2) for w_ in qsw}
                lo, hi = np.sqrt(qh ** 2 + qs ** 2), min(both.values())
                br = (lambda s: s) if reach != "no" else (lambda s: "(" + s + ")")
                b_ac, b_st = both["as it comes"], both["summed twice"]
                alone = f"{qs:.3g} ({qs01:.3g})"
                together = f"{b_ac:.3g}; {b_st:.3g}; {lo:.3g} to {hi:.3g}"
                ratio = f"{qs / qh:.3g}"
                print(f"   {name:62s} {sh:4.2f} {reach:9s}  {n:.2e}  {how:14s}   {br(alone):22s} {br(together):46s} {br(ratio)}")
                return qs, lo, hi
            for name, qty, n, f, (flo, fhi), face, src in SENSORS:
                kd = kind[qty]
                sh = share(kd, 2 * np.pi * flo * tu, 2 * np.pi * fhi * tu)
                reach = "reaches" if sh >= 0.8 else ("in part" if sh >= 0.2 else "no")
                qs, lo, hi = row(name, qty, n, sh, reach)
                res[(mname, Bk, name)] = (reach, sh, qs, qs / qh, lo, hi)
            a_face = face_hears / kf
            for name, prod in PER_AREA:
                n = prod / (np.pi * a_face ** 2)
                qs, lo, hi = row(name + ", scaled to the face", "pressure", n, 1.0, "(scaled)")
                res[(mname, Bk, name)] = ("scaled", 1.0, qs, qs / qh, lo, hi)
            res[(mname, Bk, "heat")] = (qh, qh01, qh / g_face, qh / g_face_edge)

    print("\n=== a pressure sensor outside the block, coupled by water ===")
    Zw = 1000.0 * 1500.0                                               # from memory
    for mname, lam, Ms, rho, c in mats:
        Zb = rho * c
        Tp = 2 * Zw / (Zw + Zb)
        for f in (88e6, 280e6):
            hw = heat("pressure", f, 1000.0, 1500.0)
            hb = heat("pressure", f, rho, c)
            print(f"{mname}, {f / 1e6:.0f} MHz: the block's stress passes into water times {Tp:.3f}; the water's own heat {hw:.3f} Pa/sqrt(Hz) against the block's {hb:.3f}: "
                  f"heat over answer {hw / Tp / hb:.2f} times what it is inside the block (and a sensor's own noise counts 1/{Tp:.3f} = {1 / Tp:.1f} times as much)")
    print("\n=== sources ===")
    for name, qty, n, f, fr, face, src in SENSORS:
        print(f"{name}: {src}")
    t = res[("Terfenol-D", 0.01, "silicon waveguide etalon SWED-40 (optical)")]
    u = res[("Terfenol-D", 0.1, "laser Doppler vibrometer Polytec UHF-120")]
    h = res[("Terfenol-D", 0.1, "heat")]
    print(f"\nsummary: Terfenol-D 0.01 T, SWED-40: {t[0]} ({t[1]:.2f} of the power), q {t[2]:.3g} alone, {t[3]:.3g} times heat's, with heat {t[4]:.3g} to {t[5]:.3g}; "
          f"UHF-120 at 0.1 T: {u[0]} ({u[1]:.2f}), q {u[2]:.3g}; heat at 0.1 T: {h[0]:.2f}, with the face {h[2]:.2f} (edge cell {h[3]:.2f})")
    return res


def more_listeners(seeds=(158, 14), spacings=(2.0, 3.0), modes=("quiet", 1.0, 3.0), sides=(5, 7, 14, 21), scattered=(1016,), grow=(), grow_spacing=2.0,
                   draws=1000, seed=163, record_check=(7, 14), check=False, start=None):
    """H163: more listeners. H158 and H160 listened with the 98 senders of H115 (the points of a
    5 x 5 x 5 lattice that lie on the block's faces), and H161 took it that the q a clump needs
    over the block's heat goes as one over the square root of the listeners (9800 listeners, q a
    tenth): assumed, not tried. Here the listeners are the points of an n x n x n lattice on the
    faces, n = 5, 7, 14, 21: 98, 218, 1016 and 2402 listeners (the counts of that kind nearest to
    980 and 2450). The senders stay the 98 of H115, so the grains' answers are exactly those of
    H158 and only the listening changes; one further run lets the senders grow with the listeners
    (218 and 1016, cells 2 widths apart, the streams only). As a check of the placing, 1016
    listeners scattered at random over the faces (two draws). Everything else as in H158 (cells on
    a 5 x 5 x 5 lattice 2 and 3 pulse widths apart, one grain to a cell, reading strength 0.2,
    pulses 10 time units wide, sets 158 and 14, the 27 inner cells scored; one read at a time on a
    quiet block, and streams with a read every 1 and every 3 pulse lengths) and as in H160 for
    the noise (flat in the sensor's quantity, independent from listener to listener and sample to
    sample; sigma_1 its size in one sample at one listener over the top of a cell's own answer
    there, at the mean of one over the distance; the misreads of the one-pass listeners worked out
    as tail areas, two rounds drawn, twice, with two seeds of the noise). With N listeners a
    cell's heard noise is sigma_1 times the answer over the square root of N.
    The heard sound is gathered here without storing a record a listener: for each focus and each
    cell, the listeners' delays are laid as weights on the record's time grid and the cell's sound
    run through them; that is the same linear interpolation as before (checked against it).
    Predictions, written before the run, by hand. A cell's own sound at its own focus is the
    sound itself whatever the listeners are (the delays cancel), so only what the others send and
    the noise depend on the count. (1) The listener told all the other cells: sigma_1 at 1 % and
    0.1 % misread over the square root of N/98 within 3 % of the value at 98, every count, both
    spacings, both streams, all six pairs of noise and listening. (2) Two rounds: the same within
    5 %. (3) At 2 and 3 widths the 98 listeners already sample the spread of a neighbour's delays
    finely (at 2 widths the delays spread over some 40 time units, 98 listeners give some 2.5 a
    time unit), and the focus's width is set by the block's size, not the count: the others' part
    of the cell's own answer changes by under 15 % from 98 to 2402 listeners, both ways of hearing,
    quiet block and streams; as it comes on the quiet block 0.41 to 0.58 at 2 widths and 0.28 to
    0.38 at 3. (4) So the listener who knows, cell alone, gains about as the square root of N:
    sigma_1 at 1 % misread between 0.85 and 1.25 of that, and at 0.1 % between 0.8 and 1.4.
    (5) The plain listener at 2 widths with a read every pulse length (H158: 137 of 162 as it
    comes, 93 summed twice) gains at most 6 bits with 2402 listeners: its faults lie in the cell's
    own answer in the stream (H159) and in the neighbours' share that the focus cannot part from
    the cell, and the count touches neither. (6) With the senders grown as well (1016), the
    passing reads' strays fall as one over the square root of the senders: the largest lowering
    of a hold at 2 widths with a read every pulse length falls from 0.36 to 0.39 to 0.30 to 0.36,
    and the plain listener as it comes reads 145 to 160 of 162. (7) 1016 listeners scattered at
    random give the others' part and sigma_1 of the lattice of 1016 within 10 %.
    After the run: (1) and (2) hold (two rounds and the listener told all within 1 % of the
    square root of N at 1 % misread, 2.5 % at 0.1 %, in all 24 cases a count); (3) holds summed
    twice and on the quiet block at 2 widths, and is refuted as it comes elsewhere: at 3 widths on
    the quiet block 0.34 and 0.33 fall to 0.23 and 0.25, in the streams with a read every pulse
    length by 28 to 41 %; what falls is the part from the cells beyond the 26 nearest (0.26 to
    0.11 at 3 widths, quiet), the nearest stay; it stops falling by 1016 listeners. (4) holds at
    1 % (0.97 to 1.18); at 0.1 % the cell alone misreads more than that without noise at 98 and
    none at 218 and up (3 widths), from 218 to 2402 it gains 1.30 and 0.76 of the square root.
    (5) refuted: 137 to 147 as it comes (summed twice 93 at every count). (6) refuted for the
    lowering (0.363 and 0.389 with 1016 senders, unchanged), and the plain listener's 146 is
    what the listeners alone give. (7) holds but for the cell alone in the stream with a read
    every pulse length at 3 widths (0.84 and 0.73 of the lattice's: the scattered listeners leave
    2 of 270 bits misread without noise).
    After an independent check: on the quiet block the records began only 80 time
    units before the read (as in H158), while the far cells are gathered with delays up to 139,
    208, 277, 416 time units at 2, 3, 4, 6 widths; the window then reached the grains' start-up
    ringing and the zeros before the record, and that was heard as far cells' sound. The record's
    start is now the keyword start (None: 200 time units plus the longest delay between cells before
    the read; checked against 300 at 3 widths and 700 at 4, within 0.002). With it the quiet block's
    others' part as it comes changes by under 5 % from 98 to 2402 at 2 and 3 widths (so (3) holds
    there; 0.25 to 0.27 at 3 widths, under the 0.28 to 0.38 foretold from H158's faulty 0.33), by
    -12 and +1 % at 4, and falls by 42 to 45 % at 6 widths (0.10 to 0.06; not foretold). Streams
    are not touched: their records begin at 0.9, 1100 time units before the first read at 2.0.
    The told-all listener's square root of N is an identity of this model (noise independent from
    listener to listener, the cell's own answer at its own focus independent of the listeners), and
    the two rounds use the same noise draws at every count; what was found is that two rounds keep
    reaching that floor at every count."""
    from numpy.lib.stride_tricks import sliding_window_view
    from scipy.special import ndtr
    def faces(n):
        g_ = np.linspace(0, 1, n)
        return np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
    def scatter(n, r_):
        P_ = r_.random((n, 3))
        f_ = r_.integers(0, 6, n)
        P_[np.arange(n), f_ % 3] = (f_ // 3).astype(float)
        return P_
    S98 = faces(5)
    w, width, strength = 0.01, 10.0, 0.2
    scale, dt, rec = width / w, 0.05, 10
    step = w / 5
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    d45 = np.array([np.sin(np.pi / 4), 0.0, -np.cos(np.pi / 4)])
    off = np.linspace(-3 * w, 4 * w, 141)                            # half a time unit apart
    win = np.arange(int(round(15 * w / step)) + 1)
    def follow(E, up, tt):                                           # as in H158
        m = np.where(up[:, None], 1.0, -1.0) * np.tile([1e-3, 0.0, 1.0], (len(up), 1)) / np.sqrt(1 + 1e-6)
        def rhs(m_, tau):
            x = (tau - 60.0) / scale / step
            i = int(np.clip(np.floor(x), 0, len(tt) - 2))
            f = min(max(x - i, 0.0), 1.0)
            e = (1 - f) * E[:, i] + f * E[:, i + 1] if x >= 0 else 0.0 * E[:, 0]
            h = 0.3 * min(tau / 50.0, 1.0) * d45[None] + np.stack([0 * m_[:, 2], 0 * m_[:, 2], (1 - e) * m_[:, 2]], axis=1)
            mxh = np.cross(m_, h)
            return -(mxh + 0.1 * np.cross(m_, mxh)) / 1.01
        out, rest = [], None
        for k in range(int((60.0 + (tt[-1] - tt[0]) * scale + 100.0) / dt)):
            tau = k * dt
            if tau >= 60.0 and rest is None:
                rest = m[:, 2] ** 2
            if rest is not None and k % rec == 0:
                out.append(m[:, 2] ** 2 - rest)
            k1 = rhs(m, tau); k2 = rhs(m + dt / 2 * k1, tau + dt / 2); k3 = rhs(m + dt / 2 * k2, tau + dt / 2); k4 = rhs(m + dt * k3, tau + dt)
            m = m + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            m /= np.linalg.norm(m, axis=1)[:, None]
        s = np.array(out).T
        return m[:, 2], s, tt[0] + dt * rec * np.arange(s.shape[1]) / scale
    def field(dP, cells, tk, tt):                                    # as in H158; dP: cells x senders
        E = np.zeros((len(dP), len(tt)))
        for p in range(len(dP)):
            arr = ((tk[:, None] - dP[cells]) + dP[p][None]).ravel()
            amp = (dP[cells] / dP[p][None]).ravel()
            idx = np.floor((arr - 8 * w - tt[0]) / step).astype(int)[:, None] + win[None]
            val = amp[:, None] * shape((tt[0] + step * idx - arr[:, None]) / w)
            ok = (idx >= 0) & (idx < len(tt))
            E[p] = np.bincount(idx[ok], weights=val[ok], minlength=len(tt))
        return E * strength / dP.shape[1]
    def heard_slow(dL, foci, tk, s, ts):                             # H158's way, kept for the check
        H = np.zeros((len(foci), len(dL), len(off)))
        for a_, k in enumerate(foci):
            taus = tk[a_] + off
            norm = np.sum(1 / dL[k])
            for p in range(len(dL)):
                H[a_, p] = np.sum(np.interp(taus[:, None] + dL[k][None] - dL[p][None], ts, s[p], left=0.0, right=0.0) / dL[p][None], axis=1) / norm
        return H
    def heard(dL, foci, tk, s, ts):                                  # the same, the listeners' delays laid as weights on the time grid
        h_, P, L, n_o = ts[1] - ts[0], dL.shape[0], dL.shape[1], len(off)
        H = np.zeros((len(foci), P, n_o))
        inv = 1.0 / dL
        for a_, k in enumerate(foci):
            x = (tk[a_] + off[0] + dL[k][None, :] - dL - ts[0]) / h_
            m = np.floor(x).astype(int)
            f = x - m
            wt = inv / inv[k].sum()
            lo = m.min()
            M = int(m.max() - lo + 2)
            idx = (np.arange(P)[:, None] * M + (m - lo)).ravel()
            G = (np.bincount(idx, (wt * (1 - f)).ravel(), minlength=P * M) + np.bincount(idx + 1, (wt * f).ravel(), minlength=P * M)).reshape(P, M)
            cols = lo + np.arange(M + n_o - 1)
            ok = (cols >= 0) & (cols < s.shape[1])
            seg = np.zeros((P, M + n_o - 1))
            seg[:, ok] = s[:, cols[ok]]
            H[a_] = np.einsum("pb,pjb->pj", G, sliding_window_view(seg, M, axis=1))
        return H
    if check:                                                        # the fast gathering against H158's, on made-up sounds
        r_ = np.random.default_rng(1)
        ts = np.arange(0.9, 2.5, dt * rec / scale)
        s = np.cumsum(np.cumsum(r_.standard_normal((125, len(ts))), axis=1), axis=1) * 1e-4
        ii = np.array([[a_, b_, c_] for a_ in range(-2, 3) for b_ in range(-2, 3) for c_ in range(-2, 3)])
        cells = 0.5 + 2 * w * ii
        for L_ in (S98, faces(7), scatter(300, r_)):
            dL = np.linalg.norm(cells[:, None, :] - L_[None], axis=2)
            foci = np.array([0, 13, 62, 124])
            tk = np.array([1.1, 1.3, 1.6237, 2.0])
            A_, B_ = heard_slow(dL, foci, tk, s, ts), heard(dL, foci, tk, s, ts)
            print(f"check, {len(L_)} listeners: largest heard {np.abs(A_).max():.3e}, largest difference {np.abs(A_ - B_).max():.3e}", flush=True)
        return {}, {}
    d2 = lambda A: (A[..., 2:] - 2 * A[..., 1:-1] + A[..., :-2]) / (off[1] - off[0]) ** 2 * w * w / width ** 2
    tt0 = np.arange(-8 * w, 16 * w, step)
    _, sq, tsq = follow(np.tile(strength * shape(tt0 / w), (2, 1)), np.array([True, False]), tt0)
    tmpl, tdn = np.interp(off, tsq, sq[0]), np.interp(off, tsq, sq[1])
    tq = (tmpl, tdn)
    if "quiet" in modes:                                             # the quiet answer again from records begun 300 time units before the read
        tlong = np.arange(-0.3, 16 * w, step)
        _, sq2, tsq2 = follow(np.tile(strength * shape(tlong / w), (2, 1)), np.array([True, False]), tlong)
        d_old, d_new = tmpl - tdn, np.interp(off, tsq2, sq2[0]) - np.interp(off, tsq2, sq2[1])
        print(f"the quiet up-less-down answer from records begun 80 and 300 time units before the read: largest {np.abs(d_old).max():.5f} and {np.abs(d_new).max():.5f}, "
              f"largest difference {np.abs(d_old - d_new).max():.2e}; as it comes {np.abs(d2(d_old)).max():.5f} and {np.abs(d2(d_new)).max():.5f}", flush=True)
    laws = {}
    for law, f in (("summed twice", lambda A: A), ("as it comes", d2)):
        tu, td = f(tmpl), f(tdn)
        o = off[:len(tu)] if law == "summed twice" else off[1:-1]
        X = np.stack([tu, np.ones(len(tu)), (o - o.mean()) / w], axis=1)
        laws[law] = (f, X, 0.5 * (1 + float(np.linalg.lstsq(X, td, rcond=None)[0][0])))
    ii = np.array([[a_, b_, c_] for a_ in range(-2, 3) for b_ in range(-2, 3) for c_ in range(-2, 3)])
    inner = np.flatnonzero(np.abs(ii).max(axis=1) <= 1)
    mid = int(np.flatnonzero(np.abs(ii).max(axis=1) == 0)[0])
    near = np.abs(ii[:, None, :] - ii[None, :, :]).max(axis=2) == 1  # the 26 nearest of each cell
    def score(Hu, Hd, foci, pats, quiet):                            # H158's listeners, no noise
        res = {}
        for law, (f, X, line) in laws.items():
            Fu, Fd = f(Hu), f(Hd)
            self_ = np.array([np.flatnonzero(foci == k)[0] for k in inner])
            own = np.array([Fu[r, k] - Fd[r, k] for r, k in zip(self_, inner)])
            flat = lambda v: v - X[:, 1:] @ np.linalg.lstsq(X[:, 1:], v, rcond=None)[0]
            rms = lambda v: np.sqrt(np.mean(flat(v) ** 2))
            out = {}
            for pname, bits in pats.items():
                up = ~bits
                parts = np.where(up[None, :, None], Fu, Fd)
                heard_ = parts.sum(axis=1)
                def read(est):
                    o_ = np.zeros(len(foci))
                    for r in range(len(foci)):
                        k = foci[r]
                        y = heard_[r] - Fd[r, k]
                        if est is not None:
                            others = 0.5 * (Fu[r] + Fd[r]) if isinstance(est, float) else np.where(est[:, None], Fu[r], Fd[r])
                            y = y - (others.sum(axis=0) - others[k])
                        Xk = np.stack([Fu[r, k] - Fd[r, k], X[:, 1], X[:, 2]], axis=1)
                        o_[r] = np.linalg.lstsq(Xk, y, rcond=None)[0][0]
                    return o_
                plain = np.array([np.linalg.lstsq(X, heard_[r], rcond=None)[0][0] for r in self_]) > line
                alone = read(None)[self_] > 0.5
                sh0 = read(0.5)
                r0 = sh0[self_] > 0.5
                r2 = None
                if not quiet:
                    est = sh0 > 0.5
                    for _ in range(2):
                        est = read(est) > 0.5
                    r2 = est[self_]
                u_in = up[inner]
                oth = np.mean([rms(heard_[r] - parts[r, k]) / rms(o_) for r, k, o_ in zip(self_, inner, own)])
                nb = np.mean([rms(parts[r][near[k]].sum(axis=0)) / rms(o_) for r, k, o_ in zip(self_, inner, own)])
                fa = np.mean([rms(parts[r][~near[k]].sum(axis=0) - parts[r, k]) / rms(o_) for r, k, o_ in zip(self_, inner, own)])
                out[pname] = (int((plain == u_in).sum()), int((alone == u_in).sum()), int((r0 == u_in).sum()), None if r2 is None else int((r2 == u_in).sum()), oth, nb, fa)
            res[law] = out
        return res
    def maps(n):                                                     # as in H160
        dtau = 70.0 / (n - 1)
        e = np.eye(n)
        D2 = e[2:] - 2 * e[1:-1] + e[:-2]
        Dm = np.eye(n - 1)[1:] - np.eye(n - 1)[:-1]
        L1, L1b = np.tril(np.ones((n, n - 1)), -1), np.tril(np.ones((n - 1, n - 2)), -1)
        return dtau, {"as it comes": {0: np.eye(n - 2), 1: Dm / dtau, 2: D2 / dtau ** 2},
                      "summed twice": {0: dtau ** 2 * L1 @ L1b, 1: dtau * L1, 2: e}}
    def tops(n):
        dtau = 70.0 / (n - 1)
        d = tq[0] - tq[1]
        return {2: np.abs(d).max(), 1: np.abs(np.diff(d)).max() / dtau, 0: np.abs(d[2:] - 2 * d[1:-1] + d[:-2]).max() / dtau ** 2}
    def account(Hu, Hd, bits):                                       # as in H160 (all cells are foci)
        K, P, n = Hu.shape
        dtau, Mp = maps(n)
        upf = ~bits
        out = {}
        for dom in ("as it comes", "summed twice"):
            f = (lambda A: (A[..., 2:] - 2 * A[..., 1:-1] + A[..., :-2]) / dtau ** 2) if dom == "as it comes" else (lambda A: A)
            Fu, Fd = f(Hu), f(Hd)
            m = Fu.shape[-1]
            o = np.linspace(-1, 1, m)
            X = np.stack([f(tq[0]), np.ones(m), o], axis=1)
            cp = np.linalg.pinv(X)[0]
            heard_ = np.where(upf[None, :, None], Fu, Fd).sum(axis=1)
            a, B, alone = np.zeros(K), np.zeros((K, P)), np.zeros(K)
            cM = {q: np.zeros((K, Mp[dom][q].shape[1])) for q in (0, 1, 2)}
            for r in range(K):
                c = np.linalg.pinv(np.stack([Fu[r, r] - Fd[r, r], np.ones(m), o], axis=1))[0]
                alone[r] = c @ (heard_[r] - Fd[r, r])
                a[r] = c @ (heard_[r] - Fd[r].sum(axis=0))
                B[r] = (Fu[r] - Fd[r]) @ c
                B[r, r] = 0.0
                for q in (0, 1, 2):
                    cM[q][r] = c @ Mp[dom][q]
            out[dom] = dict(plain=heard_ @ cp, line=0.5 * (1 + cp @ f(tq[1])), cpM={q: cp @ Mp[dom][q] for q in (0, 1, 2)}, alone=alone, a=a, B=B, cM=cM)
        return out
    def rounds(ac, up, noise):
        sh = ac["a"] - ac["B"].sum(axis=1) * 0.5 + noise
        est = sh > 0.5
        for _ in range(2):
            est = (ac["a"][None] - est.astype(float) @ ac["B"].T + noise) > 0.5
        return est != up[None]
    grid = np.geomspace(0.03, 3000.0, 161)
    listeners = ("plain", "knows, cell alone", "others at one half", "two rounds", "two rounds, 2nd noise seed", "told all the others")
    groups, gorder = {}, []
    def add_noise(gname, Hu, Hd, bits, norms, NL, keep=None):
        acc = account(Hu, Hd, bits)
        A = tops(Hu.shape[-1])
        up = ~bits
        sgn = np.where(up, 1.0, -1.0)
        nbar = norms.mean()
        if gname not in groups:
            groups[gname] = dict(cnt=0, miss={}, clean={}, NL=NL)
            gorder.append(gname)
        G = groups[gname]
        G["cnt"] += len(inner)
        for dom, ac in acc.items():
            for q in (0, 1, 2):
                unit = A[q] * (nbar / norms) / np.sqrt(NL)           # a cell's heard noise in one sample for sigma_1 = 1
                sd = unit * np.linalg.norm(ac["cM"][q], axis=1)
                sdp = unit * np.linalg.norm(ac["cpM"][q])
                margins = {"plain": sgn * (ac["plain"] - ac["line"]), "knows, cell alone": sgn * (ac["alone"] - 0.5),
                           "others at one half": sgn * (ac["a"] - 0.5 * ac["B"].sum(axis=1) - 0.5), "told all the others": 0.5 + 0 * sgn}
                told = None
                for L in ("plain", "knows, cell alone", "others at one half", "told all the others"):
                    mg, s_ = margins[L][inner], (sdp if L == "plain" else sd)[inner]
                    v = np.array([ndtr(-mg / (s1 * s_)).sum() for s1 in grid])
                    G["miss"][(dom, q, L)] = G["miss"].get((dom, q, L), 0.0) + v
                    G["clean"][(dom, q, L)] = G["clean"].get((dom, q, L), 0) + int((mg < 0).sum())
                    told = v
                fr = told / len(inner)
                live = np.flatnonzero((fr > 1e-7) & (fr < 0.08))     # two rounds drawn only where it can cross 1 % and 0.1 %
                for L, sd_seed in (("two rounds", seed), ("two rounds, 2nd noise seed", seed + 1)):
                    z = np.random.default_rng(sd_seed + 7919 * len(G["miss"])).standard_normal((draws, len(bits)))
                    v = told.copy()
                    for i in live:
                        v[i] = rounds(ac, up, grid[i] * sd[None] * z)[:, inner].mean(axis=0).sum()
                    G["miss"][(dom, q, L)] = G["miss"].get((dom, q, L), 0.0) + v
                    G["clean"][(dom, q, L)] = G["clean"].get((dom, q, L), 0) + int(rounds(ac, up, 0.0 * z[:1])[:, inner].sum())
        if keep is not None:
            keep.update(acc=acc, A=A, up=up, norms=norms, nbar=nbar, NL=NL)
    def at(v, cnt, target):
        fr = v / cnt
        if fr[0] >= target:
            return np.nan
        i = int(np.argmax(fr >= target))
        if fr[i] < target:
            return np.inf
        return float(np.exp(np.interp(np.log(target), np.log(np.maximum(fr[i - 1:i + 1], 1e-300)), np.log(grid[i - 1:i + 1]))))
    table, checks = {}, []
    def listening_sets(S_send, grown):
        if grown:
            return [(f"{len(S_send)} (senders too)", S_send)]
        out = [(f"{len(faces(n))}", faces(n)) for n in sides]
        for n in scattered:
            for j in range(2):
                out.append((f"{n} scattered, draw {j + 1}", scatter(n, np.random.default_rng(1630 + j))))
        return out
    runs = [(S98, False, a, mo) for a in spacings for mo in modes] + [(faces(n), True, grow_spacing, mo) for n in grow for mo in modes if mo != "quiet"]
    t0 = time.time()
    for S_send, grown, a, mode in runs:
        for sd_ in seeds:
            rng = np.random.default_rng(sd_)
            centre = 0.35 + 0.3 * rng.random(3)
            pats = {f"random {i + 1}": rng.integers(0, 2, len(ii)).astype(bool) for i in range(3)}
            pats["empty"] = np.zeros(len(ii), bool)
            pats["full"] = np.ones(len(ii), bool)
            pats["chequered"] = ii.sum(axis=1) % 2 == 0
            pats["one written"] = np.arange(len(ii)) == mid
            pats["one empty"] = np.arange(len(ii)) != mid
            order = rng.permutation(len(ii))
            cpos = centre[None] + a * w * ii
            dP = np.linalg.norm(cpos[:, None, :] - S_send[None], axis=2)
            if mode == "quiet":
                foci, turned, most = inner, 0, 0.0
                runs_q = []
                far_ = np.linalg.norm(cpos[:, None] - cpos[None], axis=2).max()     # the longest delay between two cells, gathered
                st_ = start if start is not None else -(0.2 + far_)              # records begin before the read by that and 200 time units more
                tq_ = np.arange(st_, 16 * w, step)
                print(f"    quiet block: records begin {-st_ * scale:.0f} time units before the read (longest delay between cells {far_ * scale:.0f})", flush=True)
                for k in foci:
                    E = field(dP, np.array([k]), np.array([0.0]), tq_)
                    mz_u, s_u, ts = follow(E, np.ones(len(ii), bool), tq_)
                    mz_d, s_d, _ = follow(E, np.zeros(len(ii), bool), tq_)
                    turned += int((mz_u < 0).sum() + (mz_d > 0).sum()); most = max(most, E.max())
                    runs_q.append((s_u, s_d, ts))
                tk = np.zeros(len(foci))
            else:
                foci = np.arange(len(ii))
                tk = np.zeros(len(ii)); tk[order] = 2.0 + mode * w * np.arange(len(ii))
                tt = np.arange(0.9, 3.2 + mode * w * len(ii), step)
                E = field(dP, foci, tk, tt)
                mz_u, s_u, ts = follow(E, np.ones(len(ii), bool), tt)
                mz_d, s_d, _ = follow(E, np.zeros(len(ii), bool), tt)
                turned, most = int((mz_u < 0).sum() + (mz_d > 0).sum()), E.max()
            mname = "quiet block, one read at a time" if mode == "quiet" else f"stream, a read every {mode:g} pulse lengths"
            print(f"set {sd_}, cells {a:g} widths apart, {mname}, {len(S_send)} senders: grains turned by the reading {turned}, largest lowering of a hold {most:.3f}  ({time.time() - t0:.0f} s)", flush=True)
            table[(grown, a, mode, "lowering", sd_)] = (turned, most)
            for lname, Lpos in listening_sets(S_send, grown):
                dL = np.linalg.norm(cpos[:, None, :] - Lpos[None], axis=2)
                if mode == "quiet":
                    Hu = np.concatenate([heard(dL, [k], np.zeros(1), su, ts_) for k, (su, sdn, ts_) in zip(foci, runs_q)])
                    Hd = np.concatenate([heard(dL, [k], np.zeros(1), sdn, ts_) for k, (su, sdn, ts_) in zip(foci, runs_q)])
                else:
                    Hu, Hd = heard(dL, foci, tk, s_u, ts), heard(dL, foci, tk, s_d, ts)
                res = score(Hu, Hd, foci, pats, mode == "quiet")
                for law, out in res.items():
                    rnd = [out[f"random {i + 1}"] for i in range(3)]
                    tot = lambda j: sum(r_[j] for r_ in rnd)
                    oth, nb, fa = (float(np.mean([r_[j] for r_ in rnd])) for j in (4, 5, 6))
                    table[(grown, a, mode, lname, law, sd_)] = dict(others=oth, nearest=nb, rest=fa, plain=tot(0), alone=tot(1), half=tot(2), two=None if rnd[0][3] is None else tot(3),
                                                                   other_patterns={pn: r_[:4] for pn, r_ in out.items() if not pn.startswith("random")})
                    print(f"    {lname:>26s} listeners, {law:12s}: the others' part {oth:.3f} (the 26 nearest {nb:.3f}, the rest {fa:.3f}); random bits right of 81: plain {tot(0)}, "
                          f"knows, cell alone {tot(1)}, others at one half {tot(2)}" + ("" if rnd[0][3] is None else f", two rounds {tot(3)}") + ";  other patterns: " +
                          ", ".join(f"{pn} " + "/".join(str(x_) for x_ in r_[:4] if x_ is not None) for pn, r_ in out.items() if not pn.startswith("random")), flush=True)
                if mode != "quiet":
                    norms = np.sum(1 / dL, axis=1)
                    gname = f"cells {a:g} widths apart, a read every {mode:g} pulse lengths, {lname} listeners" + (", senders as many" if grown else "")
                    for pn, bits in pats.items():
                        if pn.startswith("random") or pn in ("empty", "full"):
                            want = (not grown and sd_ == seeds[0] and pn == "random 1" and mode == modes[-1] and a == spacings[-1] and lname in [f"{len(faces(n))}" for n in record_check])
                            keep = dict(Hu=Hu, Hd=Hd, dL=dL, tk=tk, name=gname, bits=bits) if want else None
                            add_noise(gname, Hu, Hd, bits, norms, len(Lpos), keep=keep)
                            if keep is not None:
                                checks.append(keep)
                print(f"        ({time.time() - t0:.0f} s)", flush=True)
    kinds = {0: "noise flat as it comes", 1: "noise flat summed once", 2: "noise flat summed twice"}
    fmt = lambda x: "  -   " if np.isnan(x) else (" >3000" if np.isinf(x) else f"{x:6.2f}")
    sig = {}
    print("\nsigma_1 at which 1 % (and 0.1 %) of the bits are misread (two sets: 135 bits of random patterns, the empty and the full block, a set); "
          "in brackets after each: that over the square root of N/98")
    for gname in gorder:
        G = groups[gname]
        print(f"{gname}: {G['cnt']} bits; misreads without noise, as it comes: " + ", ".join(f"{L} {G['clean'][('as it comes', 0, L)]}" for L in listeners[:4]) +
              "; summed twice: " + ", ".join(f"{L} {G['clean'][('summed twice', 0, L)]}" for L in listeners[:4]))
        for q in (0, 1, 2):
            for dom in ("as it comes", "summed twice"):
                row = []
                for L in listeners:
                    s1, s01 = at(G["miss"][(dom, q, L)], G["cnt"], 0.01), at(G["miss"][(dom, q, L)], G["cnt"], 0.001)
                    sig[(gname, q, dom, L)] = (s1, s01)
                    k_ = np.sqrt(G["NL"] / 98)
                    row.append(f"{L} {fmt(s1)} ({fmt(s01).strip()}) [{s1 / k_:.2f}, {s01 / k_:.2f}]")
                print(f"    {kinds[q]:24s} listening {dom:12s}: " + ";  ".join(row), flush=True)
    # the check: the records themselves drawn, sample by sample, and gathered as the array gathers them
    print("\ncheck with the records drawn (one stream; size of a share's error, mean over cells, worked out | from the records; two rounds misread per cent, worked out | from the records):")
    rr = np.random.default_rng(seed + 100)
    for c in checks:
        n = c["Hu"].shape[-1]
        delta = 7 * w / (n - 1)
        up, norms, NL = c["up"], c["norms"], c["NL"]
        start = c["tk"][:, None] + c["dL"]
        idx0 = np.rint((start - start.min()) / delta).astype(int)
        for q, dom in ((0, "as it comes"), (2, "summed twice")):
            ac = c["acc"][dom]
            m = ac["cM"][q].shape[1]
            s1 = 1.5 * sig[(c["name"], q, dom, "two rounds")][0]
            sd1 = c["A"][q] * (c["nbar"] / norms) / np.sqrt(NL) * np.linalg.norm(ac["cM"][q], axis=1)
            sg = s1 * c["A"][q] * c["nbar"] / NL
            nd = 200
            noise = np.zeros((nd, len(up)))
            for d in range(nd):
                recd = rr.standard_normal((NL, idx0.max() + m + 1)) * sg
                xi = np.zeros((len(up), m))
                for l in range(NL):
                    xi += recd[l][idx0[:, l][:, None] + np.arange(m)[None, :]]
                xi /= norms[:, None]
                noise[d] = (ac["cM"][q] * xi).sum(axis=1)
            ind = s1 * sd1[None] * rr.standard_normal((4000, len(up)))
            print(f"    {c['name']}, {kinds[q]}, listening {dom}, sigma_1 = {s1:.2f}: {s1 * sd1.mean():.4f} | {noise.std(axis=0).mean():.4f};  "
                  f"{100 * rounds(ac, up, ind)[:, inner].mean():.2f} | {100 * rounds(ac, up, noise)[:, inner].mean():.2f}", flush=True)
    return table, sig


def how_well_the_listener_knows(parts=("A", "B", "C"), procs=2, draws=1000, noise_seeds=(165, 7),
                                speeds=(0.001, 0.003, 0.01, 0.03, -0.003), middle_known=(0.003, 0.01, 0.03, 0.1),
                                places=(0.05, 0.1, 0.2, 0.5), place_again=0.2,
                                grain=(("hold", (0.02, -0.02, 0.05, -0.05, 0.1, -0.1, 0.2, -0.2)),
                                       ("strength felt", (0.02, -0.02, 0.05, -0.05, 0.1, -0.1, 0.2, -0.2)),
                                       ("steady field", (0.05, -0.05, 0.2, -0.2)),
                                       ("friction", (0.2, -0.2, 0.5, -0.5))),
                                written=(0.04, 0.26), rec=10, n_off=141):
    """H165: how well the listener who knows must know the block and the grain. The listener who
    knows what was sent (H132) works out each cell's answer, up and down, from a model of the
    block (the sound's speed, the cells' places) and of the grain (its hold, the steady field,
    its friction, how strongly the strain lowers its hold), and fits the heard sound with it; in
    H159 it read all 880 bits of the 22 older streams taking the cell alone, with the sound as it
    comes, and H160 found what noise it stands. There the model was the block itself. Here the
    block is one thing and the model another, and the cost is counted. The streams are the 22 of
    H159 (14 runs: sets 129 and 8 in three orders, random bits and the empty block; sets 127 and 6,
    the pattern and the emptied block; sets 123, 2, 3 at the strengths 0.2 and 0.3; forty cells
    some 14 pulse widths apart, 86 other places, a read every pulse length). What is wrong:
    (a) the sound's speed: the block's sound is faster than the reader takes it by eps (0.1 %,
    0.3 %, 1 %, 3 %, and -0.3 %); the reader times its senders (the focus delays) and its
    listening with the speed it takes, so the pulses do not meet at the cell when it thinks and
    the cell's answer comes back at another moment; (a') the same, but the travel time from each
    sender to the middle of the block is measured (one pulse sent across), so only the difference
    of the ways to a cell and to the middle is wrong (0.3, 1, 3, 10 %); (b) the grain's law: the
    model's hold, steady field, friction or strength felt is the true one times 1 + eps (both
    signs); the block is read as it is, the model's answers are wrong; (c) the cells' places: each
    cell lies delta pulse widths from where the reader takes it (0.05, 0.1, 0.2, 0.5; a random
    direction a cell, the same directions for every delta; a second draw of the directions at
    0.2); the reader aims its read and its listening at the place it takes; the other places are
    known; (d) the written share changes the speed and it is not followed: the block was timed
    empty and is read holding the pattern (H155: the speed goes as 1 / sqrt(1 + g chi), chi 0.1944
    for an empty grain and 0.0498 for a written one, so a block written over the share f is faster
    by sqrt((1 + 0.1944 g) / (1 + g (0.1944 (1 - f) + 0.0498 f))) - 1); g = 0.04 (a clump of H161
    in cells 3 widths apart) and 0.26; the empty block is then read as it was timed. In (a), (a')
    and (d) the plain listener uses the same wrong delays; in (b) it uses the model grain's quiet
    answer. For each: bits right of 880 without noise for the plain listener, the knowing one
    taking the cell alone, with the others counted in at one half, and after two rounds; and the
    sigma_1 at which 1 % of the bits are misread after two rounds (as H160: noise flat in the
    sensor's own quantity, that is as it comes for listening as it comes and summed twice for
    listening summed twice, and noise flat in the sound summed once, the heat's kind; the strength
    0.2 streams, 760 bits; drawn with two seeds), listening as it comes and summed twice.
    Predictions, written before the run, by hand.
    (a) A cell's answer comes back shifted by eps times the way there and back, about 130 pulse
    widths by the mean (a listener is 64 widths away), so 0.13 widths at 0.1 %, 0.39 at 0.3 %, 1.3
    at 1 %. Listening as it comes, the knowing listener taking the cell alone misreads at most 3 of
    880 at 0.1 %, between 10 and 60 at 0.3 %, and more than the plain listener of the true model
    (65) at 1 % and 3 %: it falls to the plain count between 0.3 and 1 %. Two rounds: no misread at
    0.1 %, under 65 at 0.3 %. Summed twice (a slower answer, so a shift costs less) fewer misreads
    than as it comes at 0.3 %, and it falls to its own plain count (854 right) between 0.3 and 1 %
    too. sigma_1 for 1 % after two rounds at 0.1 %: 0.85 to 1 of the true model's. The plain
    listener in the same block, with the same wrong delays, does no better than the knowing one
    in any of these blocks.
    (a') With the travel time to the middle measured the shift is second order in a cell's
    distance from the middle: 7 to 20 widths times eps instead of 130. So: no misread at 0.3 %,
    at most 5 at 1 % (cell alone, as it comes), the fall to the plain count between 1 and 5 %, and
    for two rounds between 3 and 10 %.
    (b) An up grain's answer grows as the strength felt to the power 2.2 (H123: 0.072 and 0.1775
    at 0.2 and 0.3), falls as the hold to about the power -3 and grows as the steady field to about
    +2.5; the friction hardly enters answers this slow. The knowing listener's shares scale as the
    true answer over the modelled one, so a model that overstates the answer (strength felt or
    steady field too high, hold too low) pushes the empty cells toward the line, where the lowest
    stood at 0.53. Cell alone, as it comes: no misread added at +-2 %; 1 to 15 misreads at 5 %
    overstated; 30 to 120 at 20 % overstated (near or past the plain count); under 5 at 20 %
    understated. Two rounds: no misread at +-5 %, under 10 at +-10 %, under 65 at +-20 %. The
    friction off by +-50 %: no misread added in any listener and sigma_1 within 5 %.
    (c) At the true place the read is 0.93 of the sum at 0.5 widths (H156) and the listening is
    aimed half a width off; shares fall to about 0.97 at 0.2 widths and 0.7 to 0.8 at 0.5 as it
    comes, less summed twice. Cell alone, as it comes: no misread at 0.05 and 0.1, at most 5 at
    0.2, 5 to 60 at 0.5 widths (no fall to the plain count up to 0.5); two rounds: none up to 0.2,
    at most 5 at 0.5.
    (d) This is (a) at eps = 0.036 g for a half-written block: 0.14 % at g = 0.04 and 0.9 % at
    0.26. At g = 0.04 at most 10 misreads as it comes (cell alone); at 0.26 fewer right than the
    plain listener of the true model; the fall to the plain count at g between 0.08 and 0.3.
    After a first run on H127's two streams only (160 bits; it gave H159's counts for the true
    model), which showed the sound as it comes failing wholly at a speed 0.3 % wrong and at a hold
    10 % too low, two checks of the cause were added before the run on all streams: the shift of
    the cell's own answer found by the best fit against the model's, beside the shift foretold
    from the travel times; and the grains that turn in the model's own block.
    After the run (all 22 streams): the true model gives H159's counts and H160's sigma_1. (a) is
    refuted but for its ends: at 0.3 % every cell is read as written as it comes (the shift found,
    -4.00 time units, is the one foretold, -3.99); the fall to the plain count is between 0.1 and
    0.3 % as it comes, 0.3 and 1 % summed twice. (a') the fall between 1 and 3 %, 39 misreads at
    1 %. (b) mostly refuted: a model grain too soft by 5 to 10 % turns in the model's own block and
    everything is read as written; a stiffer one spreads the shares. (c) holds to 0.2 widths,
    refuted at 0.5. (d) refuted: g = 0.04 costs 74 of 880 as it comes. All speed results are for a
    reader that does not fit its clock; an independent check found that one
    clock shift fitted per stream from the heard answers removes the loss up to 0.3 %."""
    import multiprocessing as mp
    from scipy.special import ndtr
    g_ = np.linspace(0, 1, 5)
    S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
    N, w, width = len(S), 0.01, 10.0
    scale, dt, step = width / w, 0.05, w / 5
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    d45 = np.array([np.sin(np.pi / 4), 0.0, -np.cos(np.pi / 4)])
    off = np.linspace(-3 * w, 4 * w, n_off)
    win = np.arange(int(round(15 * w / step)) + 1)
    tt = np.arange(0.9, 3.6, step)
    chi_up, chi_dn = 0.1944, 0.0498                                  # H155 (a), computed there
    dC = np.linalg.norm(S - 0.5, axis=1)                             # the ways to the middle of the block
    grid = np.geomspace(0.03, 300.0, 33)
    base = dict(K=1.0, al=0.1, bf=0.3, gn=1.0)
    key_of = {"hold": "K", "friction": "al", "steady field": "bf", "strength felt": "gn"}
    models = [("model as it is", "", 0.0, dict(base))]
    for nm, vals in grain:
        for e in vals:
            pr = dict(base); pr[key_of[nm]] = base[key_of[nm]] * (1 + e)
            models.append((f"{nm} {100 * e:+g} %", nm + (" +" if e > 0 else " -"), abs(e), pr))
    truths = [("speed " + f"{100 * e:+g} %", "speed" if e > 0 else "", e, ("speed", e)) for e in speeds]
    truths += [("speed " + f"{100 * e:+g} %, middle known", "speed, middle known", e, ("middle", e)) for e in middle_known]
    truths += [(f"place {d:g} widths off", "place", d, ("place", d, 1)) for d in places]
    if place_again:
        truths += [(f"place {place_again:g} widths off, other directions", "", place_again, ("place", place_again, 2))]
    truths += [(f"written share, g = {g:g}", "written share", g, ("written", g)) for g in written]

    def follow(E, up, K, al, bf, gn):
        # E: (time, rows) the strain's course for each row; K, al, bf, gn: each row's hold, friction, steady field, strength felt
        R = len(up)
        m = np.where(up[:, None], 1.0, -1.0) * np.tile([1e-3, 0.0, 1.0], (R, 1)) / np.sqrt(1 + 1e-6)
        K, al, bf, gn = (np.broadcast_to(np.asarray(v, float), (R,)).copy() for v in (K, al, bf, gn))
        hx, hz, den = bf * d45[0], bf * d45[2], (1 + al * al)[:, None]
        al2 = al[:, None]
        def rhs(m_, tau):
            x = (tau - 60.0) / scale / step
            r = min(tau / 50.0, 1.0)
            if x >= 0:
                i = int(np.clip(np.floor(x), 0, len(tt) - 2))
                f = min(max(x - i, 0.0), 1.0)
                e = (1 - f) * E[i] + f * E[i + 1]
            else:
                e = 0.0
            h = np.empty_like(m_)
            h[:, 0] = r * hx
            h[:, 1] = 0.0
            h[:, 2] = r * hz + K * (1 - gn * e) * m_[:, 2]
            mxh = np.cross(m_, h)
            return -(mxh + al2 * np.cross(m_, mxh)) / den
        nk = int((60.0 + (tt[-1] - tt[0]) * scale + 100.0) / dt)
        ks = [k for k in range(nk) if k * dt >= 60.0 and k % rec == 0]
        out = np.empty((len(ks), R))
        rest, j = None, 0
        for k in range(nk):
            tau = k * dt
            if tau >= 60.0 and rest is None:
                rest = m[:, 2] ** 2
            if rest is not None and k % rec == 0:
                out[j] = m[:, 2] ** 2 - rest
                j += 1
            k1 = rhs(m, tau); k2 = rhs(m + dt / 2 * k1, tau + dt / 2); k3 = rhs(m + dt / 2 * k2, tau + dt / 2); k4 = rhs(m + dt * k3, tau + dt)
            m = m + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            m /= np.linalg.norm(m, axis=1)[:, None]
        return m[:, 2], out[:j], tt[0] + dt * rec * np.arange(j) / scale

    def world(seed, o):
        rng = np.random.default_rng(seed)
        T = 0.25 + 0.5 * rng.random((40, 3))
        pts = 0.25 + 0.5 * rng.random((100, 3))
        pts = pts[np.min(np.linalg.norm(pts[:, None, :] - T[None], axis=2), axis=1) > 5 * w]
        bits = rng.integers(0, 2, 40).astype(bool)
        order = [np.arange(40), rng.permutation(40), rng.permutation(40)][o]
        tk = np.zeros(40); tk[order] = 2.0 + w * np.arange(40)
        return T, pts, bits, tk

    def strain(T, tk, Ptrue, eps, offs, strength):
        db = np.linalg.norm(T[:, None, :] - S[None], axis=2)          # the ways to the cells as the reader takes them (speed 1)
        dtr = np.linalg.norm(Ptrue[:, None, :] - S[None], axis=2)     # the true ways
        tr = dtr / (1 + eps) + offs[None]                             # the true travel times
        E = np.zeros((len(Ptrue), len(tt)))
        for p in range(len(Ptrue)):                                   # each pulse laid onto the time grid (as H159)
            arr = ((tk[:, None] - db) + tr[p][None]).ravel()
            amp = (db / dtr[p][None]).ravel()
            idx = np.floor((arr - 8 * w - tt[0]) / step).astype(int)[:, None] + win[None]
            val = amp[:, None] * shape((tt[0] + step * idx - arr[:, None]) / w)
            ok = (idx >= 0) & (idx < len(tt))
            E[p] = np.bincount(idx[ok], weights=val[ok], minlength=len(tt))
        return E * strength / N, db, dtr, tr

    def hear(s, cols, pl, db, dtr, tr, tk, ts):
        # what the array, aimed at each cell where the reader takes it, hears of the grain in column cols[i] at place pl[i]
        H = np.zeros((40, len(cols), len(off)))
        norm = np.sum(1 / db, axis=1)
        for i, (c, p) in enumerate(zip(cols, pl)):
            sp = np.ascontiguousarray(s[:, c])
            for k in range(40):
                H[k, i] = np.sum(np.interp((tk[k] + off)[:, None] + db[k][None] - tr[p][None], ts, sp, left=0.0, right=0.0) / dtr[p][None], axis=1) / norm[k]
        return H

    def maps(n):                                                     # as H160: flat noise in the sensor's quantity into each fit
        dtau = 70.0 / (n - 1)
        e = np.eye(n)
        D2 = e[2:] - 2 * e[1:-1] + e[:-2]
        Dm = np.eye(n - 1)[1:] - np.eye(n - 1)[:-1]
        L1, L1b = np.tril(np.ones((n, n - 1)), -1), np.tril(np.ones((n - 1, n - 2)), -1)
        return dtau, {"as it comes": {0: np.eye(n - 2), 1: Dm / dtau, 2: D2 / dtau ** 2},
                      "summed twice": {0: dtau ** 2 * L1 @ L1b, 1: dtau * L1, 2: e}}

    def tops(tq, n):
        dtau = 70.0 / (n - 1)
        d = tq[0] - tq[1]
        return {2: np.abs(d).max(), 1: np.abs(np.diff(d)).max() / dtau, 0: np.abs(d[2:] - 2 * d[1:-1] + d[:-2]).max() / dtau ** 2}

    def score(heard_raw, Uraw, Draw, bits, tq, A, norms, zs):
        up = ~bits
        n = heard_raw.shape[-1]
        dtau, M = maps(n)
        sgn = np.where(up, 1.0, -1.0)
        res = {}
        for dom in ("as it comes", "summed twice"):
            f = (lambda Y: (Y[..., 2:] - 2 * Y[..., 1:-1] + Y[..., :-2]) / dtau ** 2) if dom == "as it comes" else (lambda Y: Y)
            heard, U, Dc = f(heard_raw), f(Uraw), f(Draw)
            m = heard.shape[-1]
            o = np.linspace(-1, 1, m)
            cp = np.linalg.pinv(np.stack([f(tq[0]), np.ones(m), o], axis=1))[0]
            line = 0.5 * (1 + cp @ f(tq[1]))
            plain = heard @ cp
            alone, a, B = np.zeros(40), np.zeros(40), np.zeros((40, 40))
            cM = {q: np.zeros((40, M[dom][q].shape[1])) for q in (0, 1, 2)}
            for r in range(40):
                c = np.linalg.pinv(np.stack([U[r, r] - Dc[r, r], np.ones(m), o], axis=1))[0]
                alone[r] = c @ (heard[r] - Dc[r, r])
                a[r] = c @ (heard[r] - Dc[r].sum(axis=0) - U[r, 40:].sum(axis=0))   # the other places are known to be empty
                B[r] = (U[r, :40] - Dc[r]) @ c
                B[r, r] = 0.0
                for q in (0, 1, 2):
                    cM[q][r] = c @ M[dom][q]
            half = a - 0.5 * B.sum(axis=1)
            def rounds(noise):
                est = (half + noise) > 0.5
                for _ in range(2):
                    est = (a[None] - est.astype(float) @ B.T + noise) > 0.5
                return est != up[None]
            cnt = np.array([((plain > line) == up).sum(), ((alone > 0.5) == up).sum(), ((half > 0.5) == up).sum(), 40 - rounds(np.zeros((1, 40))).sum()])
            ext = (alone[up].min() if up.any() else np.nan, alone[bits].max() if bits.any() else np.nan)
            curves = {}
            for kind, q in (("own", 0 if dom == "as it comes" else 2), ("summed once", 1)):
                sd = A[q] * (norms.mean() / norms) / np.sqrt(N) * np.linalg.norm(cM[q], axis=1)
                curves[(kind, "alone")] = np.array([ndtr(-sgn * (alone - 0.5) / (s1 * sd)).sum() for s1 in grid])
                for i, z in enumerate(zs):
                    curves[(kind, "two rounds", i)] = np.array([rounds(s1 * sd[None] * z).mean(axis=0).sum() for s1 in grid])
            res[dom] = dict(cnt=cnt, ext=ext, curves=curves)
        return res

    # the quiet answers (one grain, one read on a quiet block) of every model grain, for the plain listener and the noise's scale
    strengths = sorted({0.2} | ({0.3} if "C" in parts else set()))
    rows = [(st, mi, u) for st in strengths for mi in range(len(models)) for u in (True, False)]
    Eq = np.stack([st * shape((tt - 2.0) / w) for st, _, _ in rows], axis=1)
    _, sq, tsq = follow(Eq, np.array([u for _, _, u in rows]), *[np.array([models[mi][3][kk] for _, mi, _ in rows]) for kk in ("K", "al", "bf", "gn")])
    quiet = {}
    for i in range(0, len(rows), 2):
        st, mi, _ = rows[i]
        quiet[(st, mi)] = (np.interp(2.0 + off, tsq, sq[:, i]), np.interp(2.0 + off, tsq, sq[:, i + 1]))
    A_of = {st: tops(quiet[(st, 0)], n_off) for st in strengths}

    def one_stream(job):
        part, seed, o, st, pats = job
        T, pts, bits, tk = world(seed, o)
        P = np.concatenate([T, pts])
        nP = len(P)
        pat_bits = {pn: (bits if pn == "random bits" else np.zeros(40, bool)) for pn in pats}
        worlds = []                                                   # (true places, eps, offsets) for each truth
        for _, _, _, spec in [("", "", 0.0, ("base",))] + truths:
            Pt, eps, offs = P.copy(), 0.0, np.zeros(N)
            if spec[0] == "speed":
                eps = spec[1]
            elif spec[0] == "middle":
                eps = spec[1]
                offs = dC * (1 - 1 / (1 + eps))                       # the travel time to the middle is right
            elif spec[0] == "place":
                u = np.random.default_rng([spec[2], seed, o]).standard_normal((40, 3))
                Pt[:40] += spec[1] * w * u / np.linalg.norm(u, axis=1)[:, None]
            elif spec[0] == "written":
                g, fw = spec[1], bits.mean()
                eps = np.sqrt((1 + chi_up * g) / (1 + g * (chi_up * (1 - fw) + chi_dn * fw))) - 1
            worlds.append((Pt, eps, offs))
        blocks, geo = [], []
        for Pt, eps, offs in worlds:
            E, db, dtr, tr = strain(T, tk, Pt, eps, offs, st)
            blocks.append((E, base))
            geo.append((db, dtr, tr, eps))
        for _, _, _, pr in models[1:]:
            blocks.append((blocks[0][0], pr))
        Eb = np.ascontiguousarray(np.concatenate([np.concatenate([E, E[:40]]) for E, _ in blocks]).T)
        upb = np.tile(np.concatenate([np.ones(nP, bool), np.zeros(40, bool)]), len(blocks))
        prm = [np.repeat([pr[kk] for _, pr in blocks], nP + 40) for kk in ("K", "al", "bf", "gn")]
        mz, s, ts = follow(Eb, upb, *prm)
        del Eb
        def H_of(b, g_i):
            db, dtr, tr, _ = geo[g_i]
            c0 = b * (nP + 40)
            Hu = hear(s, range(c0, c0 + nP), range(nP), db, dtr, tr, tk, ts)
            Hd = hear(s, range(c0 + nP, c0 + nP + 40), range(40), db, dtr, tr, tk, ts)
            turned = int((mz[c0:c0 + nP] < 0).sum() + (mz[c0 + nP:c0 + nP + 40] > 0).sum())
            return Hu, Hd, turned
        def heard_of(Hu, Hd, b_):
            return Hu[:, 40:].sum(axis=1) + np.where(b_[None, :, None], Hd, Hu[:, :40]).sum(axis=1)
        norms = np.sum(1 / geo[0][0], axis=1)
        A = A_of[st]
        zs_of = {pn: [np.random.default_rng([ns, seed, o, int(round(10 * st)), ip]).standard_normal((draws, 40)) for ns in noise_seeds] for ip, pn in enumerate(pats)}
        Hu0, Hd0, t0 = H_of(0, 0)
        dtau = 70.0 / (n_off - 1)
        d2 = lambda Y: Y[..., 2:] - 2 * Y[..., 1:-1] + Y[..., :-2]
        def lag(Hu, Hd, g_i):
            # the check of the cause: by how much the cell's own up-less-down answer comes back shifted against the model's
            # (best correlation over shifts of up to 20 time units, as it comes and summed twice), and the shift foretold:
            # the mean over senders of (true - taken travel time), plus the same over listeners weighted by one over the way
            db, dtr, tr, _ = geo[g_i]
            fore = np.mean([np.mean(tr[k] - db[k]) + np.sum((tr[k] - db[k]) / dtr[k]) / np.sum(1 / dtr[k]) for k in range(40)]) * scale
            got = []
            for f in (d2, lambda Y: Y):
                ls = []
                for k in range(40):
                    y, t = f(Hu[k, k] - Hd[k, k]), f(Hu0[k, k] - Hd0[k, k])
                    best, bl = -2.0, 0
                    for L in range(-40, 41):
                        a_, b_ = (y[L:], t[:len(t) - L]) if L >= 0 else (y[:L], t[-L:])
                        cc = np.dot(a_ - a_.mean(), b_ - b_.mean()) / (np.linalg.norm(a_ - a_.mean()) * np.linalg.norm(b_ - b_.mean()) + 1e-300)
                        if cc > best:
                            best, bl = cc, L
                    ls.append(bl * dtau)
                got.append(float(np.mean(ls)))
            return fore, got[0], got[1]
        # the as-it-comes and summed-twice answers' main frequency (peak of the spectrum of the cell's own up-less-down answer)
        fr_ = 2 * np.pi * np.fft.rfftfreq(4 * n_off, dtau)
        peak = [float(np.mean([fr_[np.argmax(np.abs(np.fft.rfft(f(Hu0[k, k] - Hd0[k, k]), 4 * n_off)))] for k in range(40)])) for f in (d2, lambda Y: Y)]
        out = {"peak": peak}
        base_heard = {pn: heard_of(Hu0, Hd0, pat_bits[pn]) for pn in pats}
        out["model as it is"] = ({pn: score(base_heard[pn], Hu0, Hd0, pat_bits[pn], quiet[(st, 0)], A, norms, zs_of[pn]) for pn in pats}, t0, 0.0)
        for i, (name, _, _, spec) in enumerate(truths):
            Hu, Hd, tn = H_of(i + 1, i + 1)
            res = {}
            for pn in pats:
                if spec[0] == "written" and pn != "random bits":
                    res[pn] = out["model as it is"][0][pn]                # the block read as it was timed
                else:
                    res[pn] = score(heard_of(Hu, Hd, pat_bits[pn]), Hu0, Hd0, pat_bits[pn], quiet[(st, 0)], A, norms, zs_of[pn])
            out[name] = (res, tn, geo[i + 1][3], lag(Hu, Hd, i + 1))
        for mi in range(1, len(models)):
            Hu, Hd, tm = H_of(len(worlds) + mi - 1, 0)                 # tm: grains turned by the reading in the model's own block
            out[models[mi][0]] = ({pn: score(base_heard[pn], Hu, Hd, pat_bits[pn], quiet[(st, mi)], A, norms, zs_of[pn]) for pn in pats}, tm, 0.0, None)
        out["model as it is"] = out["model as it is"] + (None,)
        return out

    jobs = []
    if "A" in parts:
        jobs += [("A", seed, o, 0.2, ("random bits", "empty block")) for seed in (129, 8) for o in range(3)]
    if "B" in parts:
        jobs += [("B", seed, 0, 0.2, ("random bits", "empty block")) for seed in (127, 6)]
    if "C" in parts:
        jobs += [("C", seed, 0, st, ("random bits",)) for st in (0.2, 0.3) for seed in (123, 2, 3)]
    t_start = time.time()
    results = {}
    if procs <= 1:
        for j, job in enumerate(jobs):
            results[j] = one_stream(job)
            print(f"   stream {j + 1} of {len(jobs)} done ({time.time() - t_start:.0f} s)", flush=True)
    else:
        ctx = mp.get_context("fork")
        qout = ctx.Queue()
        def worker(mine):
            for j in mine:
                qout.put((j, one_stream(jobs[j])))
        ps = [ctx.Process(target=worker, args=(list(range(i, len(jobs), procs)),)) for i in range(procs)]
        for p_ in ps:
            p_.start()
        for _ in range(len(jobs)):
            j, r = qout.get()
            results[j] = r
            print(f"   stream {j + 1} of {len(jobs)} done ({time.time() - t_start:.0f} s)", flush=True)
        for p_ in ps:
            p_.join()

    names = ["model as it is"] + [t[0] for t in truths] + [m_[0] for m_ in models[1:]]
    fam = {"model as it is": ("", 0.0)}
    fam.update({t[0]: (t[1], t[2]) for t in truths})
    fam.update({m_[0]: (m_[1], m_[2]) for m_ in models[1:]})
    doms = ("as it comes", "summed twice")
    agg = {}
    for nm in names:
        a_ = {dom: dict(cnt=np.zeros(4, int), lo=9.0, hi=-9.0, curves={}, bits={}) for dom in doms}
        turned, epss, lags = 0, [], []
        for j, job in enumerate(jobs):
            res, tn, eps, lg = results[j][nm]
            turned += tn
            epss.append(eps)
            if lg is not None:
                lags.append(lg)
            st = job[3]
            for pn, r in res.items():
                for dom in doms:
                    d_ = a_[dom]
                    d_["cnt"] += r[dom]["cnt"]
                    lo_, hi_ = r[dom]["ext"]
                    d_["lo"] = min(d_["lo"], lo_) if np.isfinite(lo_) else d_["lo"]
                    d_["hi"] = max(d_["hi"], hi_) if np.isfinite(hi_) else d_["hi"]
                    for ck, v in r[dom]["curves"].items():
                        d_["curves"][(st,) + ck] = d_["curves"].get((st,) + ck, 0.0) + v
                    d_["bits"][st] = d_["bits"].get(st, 0) + 40
        agg[nm] = (a_, turned, epss, lags)
    def at(v, cnt, target):                                          # as H160
        fr = v / cnt
        if fr[0] >= target:
            return np.nan
        i = np.argmax(fr >= target)
        if fr[i] < target:
            return np.inf
        return float(np.exp(np.interp(np.log(target), np.log(np.maximum(fr[i - 1:i + 1], 1e-300)), np.log(grid[i - 1:i + 1]))))
    fmt = lambda x: "  -  " if np.isnan(x) else (">300 " if np.isinf(x) else f"{x:5.2f}")
    total = sum(40 * len(job[4]) for job in jobs)
    print(f"\n{len(jobs)} runs, {total} bits; {time.time() - t_start:.0f} s")
    print("columns, for each way of listening: right of " + str(total) + ": plain; knows, cell alone; others at one half; two rounds | the knowing listener's shares taking the cell alone: lowest empty cell, highest written cell |"
          " sigma_1 at 1 % misread after two rounds, strength 0.2 (" + ", ".join(f"{agg[names[0]][0][doms[0]]['bits'][st]} bits at {st}" for st in strengths) + "): noise flat in the sensor's own quantity, seeds 1 / 2; noise flat summed once, seeds 1 / 2; cell alone, own noise"
          + ("; the same at the strength 0.3: own, summed once" if 0.3 in strengths else ""))
    base_right = {dom: int(agg["model as it is"][0][dom]["cnt"][0]) for dom in doms}
    peaks = np.mean([results[j]["peak"] for j in range(len(jobs))], axis=0)
    print(f"the cell's own up-less-down answer in the model as it is: main frequency {peaks[0]:.3f} as it comes, {peaks[1]:.3f} summed twice (radians a time unit; the grain's own: 0.733 empty, 1.183 written)")
    summary = {}
    for nm in names:
        a_, turned, epss, lags = agg[nm]
        is_model = any(nm == m_[0] for m_ in models[1:])
        extra = f"   (grains turned by the reading{' in the model' if is_model else ''}: {turned}" + (f"; eps of the speed from {min(epss) * 100:.3f} to {max(epss) * 100:.3f} %" if "written" in nm else "")
        if lags:
            lg = np.mean(lags, axis=0)
            extra += f"; the cell's answer comes back shifted by {lg[1]:+.2f} time units as it comes, {lg[2]:+.2f} summed twice (best fit), {lg[0]:+.2f} foretold from the travel times"
        print(f"{nm}{extra})")
        for dom in doms:
            d_ = a_[dom]
            c = d_["cnt"]
            s_ = {}
            for st in strengths:
                for kind in ("own", "summed once"):
                    for i in range(len(noise_seeds)):
                        s_[(st, kind, i)] = at(d_["curves"][(st, kind, "two rounds", i)], d_["bits"][st], 0.01)
                    s_[(st, kind, "alone")] = at(d_["curves"][(st, kind, "alone")], d_["bits"][st], 0.01)
            line = (f"    {dom:13s} {c[0]:4d} {c[1]:4d} {c[2]:4d} {c[3]:4d} | {d_['lo']:+.2f} {d_['hi']:+.2f} | "
                    f"{fmt(s_[(0.2, 'own', 0)])} / {fmt(s_[(0.2, 'own', 1)])};  {fmt(s_[(0.2, 'summed once', 0)])} / {fmt(s_[(0.2, 'summed once', 1)])};  {fmt(s_[(0.2, 'own', 'alone')])}")
            if 0.3 in strengths:
                line += f" | {fmt(s_[(0.3, 'own', 0)])}; {fmt(s_[(0.3, 'summed once', 0)])}"
            print(line, flush=True)
            summary[(nm, dom)] = dict(right=[int(x) for x in c], lowest_empty=round(float(d_["lo"]), 3), highest_written=round(float(d_["hi"]), 3),
                                      sigma1_own=round(float(s_[(0.2, "own", 0)]), 3), sigma1_once=round(float(s_[(0.2, "summed once", 0)]), 3))
    print("\nwhere the knowing listener falls to the plain listener's count of the true model (" + ", ".join(f"{dom}: {base_right[dom]}" for dom in doms) + "):")
    for fname in sorted({v[0] for v in fam.values() if v[0]}):
        mem = sorted([nm for nm in names if fam[nm][0] == fname], key=lambda nm: fam[nm][1])
        for dom in doms:
            txt = []
            for li, ln in ((1, "cell alone"), (3, "two rounds")):
                prev, hit = 0.0, None
                for nm in mem:
                    if agg[nm][0][dom]["cnt"][li] <= base_right[dom]:
                        hit = (prev, fam[nm][1]); break
                    prev = fam[nm][1]
                txt.append(f"{ln}: " + (f"between {hit[0]:g} and {hit[1]:g}" if hit else f"not up to {fam[mem[-1]][1]:g}"))
            txt.append("plain listener in the same block, right: " + ", ".join(f"{fam[nm][1]:g}: {agg[nm][0][dom]['cnt'][0]}" for nm in mem))
            print(f"    {fname:20s} {dom:13s} " + ";  ".join(txt))
    return summary


def grains_of_one_clump(part="dipole", seeds=(166, 7), dt=0.05, width=10.0, size=0.83, spread=0.05,
                        after=300.0, amps=(0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.70, 0.80, 0.90),
                        dips=(0.0, 0.01, 0.02, 0.03, 0.05, 0.07, 0.1, 0.15, 0.2, 0.4, 1.0), shapes=(("cube", 8), ("cube", 27), ("cube", 64), ("random", 64)),
                        f_random=0.3, fills=(0.02, 0.05, 0.15, 0.3), kinds=("cube", "random"), self_sound=1.0, smooth_mutual=True,
                        read_strengths=(0.2, 0.3), starts=("up", "down", "half random", "half z", "half x"), random_fills=(0.02, 0.05, 0.15)):
    """H166: the grains of one clump acting on each other. Until now the grains of a cell were
    independent (H126) and a clump was one source (H157). In a real clump they act on each other in
    two ways. (1) Magnetically: each grain is a small magnet, and its field acts on its neighbours;
    the field of grain j at grain i, in units of the anisotropy field, is
        h_ij = (M_s / B_k) V_j / (4 pi r^3) (3 rr - 1) m_j,
    which favours neighbours end to end (along the easy axis) standing alike and neighbours side by
    side standing opposite. With grains filling a share f of the clump, r counted in the clump's
    volume per grain a (a^3 = V_j / f), this is D (a/r)^3 (3 rr - 1) m_j with the one number
    D = (M_s / B_k) f / (4 pi), the dipole number (`dipole_number`). (2) Through the strain: a grain
    whose m_z^2 changes sends sound (H157's law, e = kappa V s''(t - r/c) / (4 pi c^2 r)); within the
    clump it is the same law, with the delay r/c kept (the clump is 0.83 pulse widths across, 8 time
    units of travel for pulses 10 wide). In this scalar wave a grain that leans and stays leaned
    strains nothing around it; only change does. A real solid also has a part that stays (the field
    of a strained inclusion falls as 1/r^3); it is not in our model, and is tried only as a stand-in
    of the same form as the magnetic one: e_i = sign kappa f / (4 pi) sum (a/r)^3 (3 cos^2 - 1)
    (m_zj^2 - 1), with either sign (the form and sign are assumed, not derived).
    The clump: N = 8, 27, 64 grains on a cube of side 0.83 pulse widths (H157's clump), or 64 at
    random in a ball of the same volume (no two closer than the grains' diameter at the share
    f_random); each grain with its own hold (spread 5 %, H126), easy axes all along z, the steady
    field 0.3 at 45 degrees (H120), friction 0.1, the equation of motion of H119 with RK4 and
    dt = 0.05. The clump at a random target of the block of H115 (98 senders), each grain getting
    the lowering the write leaves at its own place (H156), pulses 10 time units wide. Rows: writes
    from all up at the strengths 0.30 to 0.90 and the full 0.667; reads at 0.2 and 0.3 of an
    unwritten (all up) and a written (all down) clump; no pulse at all from all up, all down, and
    half turned (a random half, the lower half in z, the half at x < 0).
    Material values: M_s / B_k for Terfenol-D 10, 33, 100 at B_k = 0.1, 0.03, 0.01 T (M_s 1.0 T, from
    memory, as in H130; not found in the two sources fetched on 5 Dec 2026), for Galfenol 17 to 170
    (M_s 1.7 T, looked up in H130); kappa from H130's values as in H155.
    Predictions, written before the run.
    (1) The dipole number for Terfenol-D of 0.1 T is 0.040 to 0.40 for f from 0.05 to 0.5; ten times
    that for 0.01 T; Galfenol of 0.1 T 0.068 to 0.68 (arithmetic).
    (2) Without pulses, an unwritten clump (all up, against the field) keeps every grain for
    D <= 0.05 in every geometry. In the cube of 64 the first grains turn by themselves at a D between
    0.1 and 0.3 (on the faces, where side-by-side neighbours outweigh those end to end); the cube of
    8 stands to D >= 0.2 (by hand the field along z from the other seven is zero when all stand
    alike); a random packing breaks at a D 1.5 to 3 times smaller than the cube of 64 (its closest
    pairs are nearer). A written clump stands at least to the D where the unwritten one breaks.
    (3) Writes: for D <= 0.05 the full write turns every grain in every geometry and set, and the
    strength at which all grains turn differs from that of independent grains by under 0.03 (less
    than one step of the scan). At D >= 0.4 the full write does not leave the clump turned as one:
    at least a quarter of its grains stand against the field after it, and of the side-by-side
    neighbour pairs over 0.3 are opposite, of the end-to-end pairs under 0.1.
    (4) Reads at 0.2: for D <= 0.05 the clump's answer (the dip of its mean m_z^2, summed twice) is
    within 10 % of that of independent grains, up and down, and no grain is changed; at D = 0.2 the
    ratio of the unwritten to the written answer is over 20 % below that of independent grains.
    (5) A half-turned clump left alone stays exactly (no grain changes) for D <= 0.05 in all three
    halvings; at D = 0.2 the halves on top of each other (end to end across the border) lose grains
    while the halves side by side keep them: the split across z relaxes at a lower D than the split
    across x.
    (6) The strain in the scalar model (H157's law, delays kept) changes no final state against
    the magnetic coupling alone and moves no write threshold by a step (0.05), for Galfenol at every
    f and Terfenol-D of 0.1 T up to f = 0.15; for Terfenol-D of 0.01 T at f >= 0.15 the strain alone
    (magnets off) leaves grains unturned or turns written grains back in the full write.
    (7) The stand-in for the lasting strain (either sign, 0.17 of the dipole number for Terfenol-D)
    moves the write threshold by under 0.05 at f <= 0.3 for Terfenol-D of 0.1 T.
    (8) What follows for the store: a clump of Terfenol-D grains of 0.1 T acts as independent grains
    only for f up to 0.05 to 0.1; for the softest grains (0.01 T) f must be under about 0.01.
    After the first trial run (small sets, 50 time units after the pulse; before any result here
    was taken): with the sound between grains alone and no pulse at all, 31 of 64 grains of an
    unwritten clump of Terfenol-D 0.03 T at f = 0.3 turned by themselves. A fault in our model, not
    in the grains: each grain got the delayed sound of the others but not its own, and the part of
    the delayed law that carries energy away, -q W^3 s'''/(4 pi) (the first term of
    q W^2 s''(tau - rho W)/(4 pi rho) that does not fall with rho), was missing for the grain itself,
    so grains swinging against each other fed one another. Tried first as that term alone (s'''
    from the stored s'', 2.5 steps late): worse, 34 of 64 turned by themselves even for Terfenol-D
    0.1 T (a third rate of change taken late feeds the fastest swings; the time step is what grows).
    Now each grain hears its own sound as a ball of radius b hears itself: the delayed law averaged
    over pairs of points of the ball, whose distances d have the density
    p(d) = 3 d^2 / b^3 (1 - 3d/(4b) + d^3/(16 b^3)), so the grain's own e is
    q W^2 / (4 pi) times the sum over d of p(d)/d s''(tau - d W) (16 bins of d; all weights together
    6/(5b), the known self-energy of a uniform ball; `self_sound`). This holds both the part that
    carries energy away and the part that does not, with no third rate of change, and the sum over
    grains of 1/r with 6/(5b) on the diagonal is that of balls, which cannot feed itself. The
    smoke test is the rows with no pulse: an unwritten clump with only the sound must keep every
    grain. Second trial: it did for Terfenol-D 0.1 T and Galfenol, but not for Terfenol-D 0.03 T at
    f = 0.3 (31 of 64 by themselves). Cause, found by arithmetic: the grain's own sound was now a
    ball's, the others' still a point's; the part that carries energy away must then be the same
    for both, and it is not at kb near 1, which is just the grains' own swing here (b W = 0.86
    time units at f = 0.3). Between two balls the delayed law is a point's times F(kb)^2, F the
    ball's form factor (outside a ball its sound is a point's times F, and the mean over a ball of
    such a wave is its value at the centre times F); in time, each source's s'' is smoothed by the
    spread of b (u - v) along a line before it is sent (`smooth_mutual`). With that the whole is
    the sound of 64 balls, which takes energy away and never gives it.
    After the run: (1) holds; (2) holds for cubes, refuted for dilute random clumps (touching
    pairs turn grains at D = 0.04); (3) refuted: 64 grains are written as one only to D = 0.02
    (27: 0.03, 8: 0.05), and strong writes leave more grains standing than middle ones; (4)
    refuted: the unwritten answer grows by up to 15 % at D = 0.02 and 84 % at 0.05, and reads turn
    grains from D = 0.03; (5) half: halves side by side stay, halves on top relax from D = 0.03,
    a random half loses grains at 0.05; (6) refuted: the sound alone never turns or holds a grain
    (40 cases), it only slows the turning; (7) holds where there is a threshold; (8) refuted:
    f about 0.025 for Terfenol-D of 0.1 T, 0.0025 for 0.01 T."""
    g_ = np.linspace(0, 1, 5)
    S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
    NS, w, full = len(S), 0.01, 0.4 / 0.6
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    d45 = np.array([np.sin(np.pi / 4), 0.0, -np.cos(np.pi / 4)])
    tt1 = np.arange(-10 * w, 16 * w, w / 10)
    W = width
    scale = W / w
    t_on = 60.0
    n = int(round((t_on + (tt1[-1] - tt1[0]) * scale + after) / dt))
    tau_half = 0.5 * dt * np.arange(2 * n + 1)
    i_rest = int(round((t_on + 4 * W) / dt))                         # quiet, before the pulse arrives
    i_win = (int(round((t_on + 6 * W) / dt)), int(round((t_on + 14 * W) / dt)))
    def field(P, T):
        dT = np.linalg.norm(T[None] - S, axis=1)
        dP = np.linalg.norm(P[:, None, :] - S[None], axis=2)
        return np.sum((dT[None] / dP)[:, :, None] * shape((tt1[None, None, :] + dT[None, :, None] - dP[:, :, None]) / w), axis=1) / NS
    on_grid = lambda E: np.stack([np.interp((tau_half - t_on) / scale + tt1[0], tt1, row, left=0.0, right=0.0) for row in E])
    mats = []                                                         # name, M_s / B_k, kappa
    mu0 = 4e-7 * np.pi * (1 + 5.5e-10)
    for name, lam, Ms, rho, c in (("Terfenol-D", 1000e-6, 1.0, 9250.0, 1800.0), ("Galfenol", 250e-6, 1.7, 7800.0, 2800.0)):
        for Bk in ((0.1, 0.03, 0.01) if name == "Terfenol-D" else (0.1, 0.01)):
            K = Bk * Ms / (2 * mu0)
            mats.append((f"{name} {Bk:g} T", Ms / Bk, (1.5 * lam) ** 2 * rho * c * c / K))

    def clump(kind, N, f, rng):
        vol = size ** 3 / N                                           # widths^3 of clump per grain
        a = vol ** (1 / 3)
        if kind == "cube":
            k_ = round(N ** (1 / 3))
            g1 = (np.arange(k_) - (k_ - 1) / 2) * a
            return np.array([[x_, y_, z_] for x_ in g1 for y_ in g1 for z_ in g1]), a, a
        R = size * (3 / (4 * np.pi)) ** (1 / 3)
        d = a * (6 * f / np.pi) ** (1 / 3)
        for attempt in range(40):
            P = []
            tries = 0
            while len(P) < N and tries < 200000:
                x = (2 * rng.random(3) - 1) * R
                tries += 1
                if x @ x <= R * R and all(np.sum((x - p) ** 2) >= d * d for p in P):
                    P.append(x)
            if len(P) == N:
                return np.array(P), a, d
            d *= 0.98
        raise RuntimeError("no packing")

    def run(P, a, holds, E_unit, rows, cfgs, rng, fill):
        # rows: (label, amplitude, start); cfgs: (label, D, kdyn, kstat)
        N, B, C = len(P), len(rows), len(cfgs)
        r = P[:, None, :] - P[None, :, :]
        dist = np.linalg.norm(r, axis=2)
        np.fill_diagonal(dist, np.inf)
        rh = r / dist[:, :, None]
        T0 = (a / dist)[:, :, None, None] ** 3 * (3 * rh[:, :, :, None] * rh[:, :, None, :] - np.eye(3)[None, None])
        T0 = T0.transpose(0, 2, 1, 3).reshape(3 * N, 3 * N)           # h_i = sum_j T0[i, j] m_j
        Sst = (a / dist) ** 3 * (3 * rh[:, :, 2] ** 2 - 1)
        Dc = np.array([c_[1] for c_ in cfgs])
        kst = np.array([c_[3] for c_ in cfgs])
        dyn = [i for i, c_ in enumerate(cfgs) if c_[2] != 0]
        kdy = np.array([cfgs[i][2] for i in dyn])
        dfin = np.where(np.isfinite(dist), dist, 0.0)
        G = (size ** 3 / N) * W * W / (4 * np.pi * np.where(dfin > 0, dfin, 1.0))
        np.fill_diagonal(G, 0.0)
        # a grain's own sound, averaged over the grain (a ball of radius b): two points of a ball lie d
        # apart with the density p(d) = 3 d^2 / b^3 (1 - 3 d / (4 b) + d^3 / (16 b^3)); its own sound
        # there is q W^2 s''(tau - d W) / (4 pi d), so the weights are p(d) / d over bins of d
        vol = size ** 3 / N
        b_ = (3 * fill * vol / (4 * np.pi)) ** (1 / 3)
        edges = np.linspace(0.0, 2 * b_, 17)
        Fp = lambda d: 3 * d ** 2 / (2 * b_ ** 3) - 3 * d ** 3 / (4 * b_ ** 4) + 3 * d ** 5 / (80 * b_ ** 6)   # integral of p(d) / d
        wself = Fp(edges[1:]) - Fp(edges[:-1])
        dself = np.maximum(2, np.rint(0.5 * (edges[:-1] + edges[1:]) * W / dt)).astype(int)
        wself *= vol * W * W / (4 * np.pi) * self_sound              # sum of the weights: 6 / (5 b) times that
        # between two grains (balls) the delayed law is that of two points times the ball's form factor
        # squared (outside a ball its sound is a point's times F(kb), and a ball hears the mean over
        # itself, again F(kb)); in time that is the source's s'' smoothed by the spread of
        # b (u - v) along a line, u, v points of a unit ball: the line density of a ball,
        # 3 (1 - z^2) / 4, convolved with itself, here on the time grid (half-width 2 b W)
        M_ = int(np.ceil(b_ * W / dt))
        zz = (np.arange(-M_, M_ + 1) * dt / W) / b_
        rho1 = np.clip(1 - zz ** 2, 0.0, None)
        gfil = np.convolve(rho1, rho1) if smooth_mutual else np.r_[np.zeros(2 * M_), 1.0, np.zeros(2 * M_)]
        gfil = gfil / gfil.sum()
        Mf = 2 * M_                                                   # the smoothed s'' at step k is known at step k + Mf
        Dl = np.maximum(Mf + 2, np.rint(dfin * W / dt)).astype(int)
        np.fill_diagonal(Dl, Mf + 2)
        Rr = int(max(Dl.max(), dself.max(), 2 * Mf + 2)) + 4
        Jx = np.broadcast_to(np.arange(N)[None, :], (N, N))
        up = np.array([1e-3, 0.0, 1.0]) / np.sqrt(1 + 1e-6)
        m = np.zeros((C, B, N, 3))
        for b, (_, _, start) in enumerate(rows):
            sgn = np.ones(N)
            if start == "down":
                sgn = -sgn
            elif start == "half random":
                sgn[rng.permutation(N)[:N // 2]] = -1
            elif start == "half z":
                sgn[np.argsort(P[:, 2], kind="stable")[:N // 2]] = -1
            elif start == "half x":
                sgn[np.argsort(P[:, 0], kind="stable")[:N // 2]] = -1
            m[:, b] = up[None] * np.stack([np.ones(N), np.ones(N), sgn], axis=1)
        start_sign = np.sign(m[..., 2]).copy()
        Amp = np.array([r_[1] for r_ in rows])
        kh = holds[None, None, :]
        def rhs(m_, ep, ed, tau):
            # ep: pulse lowering (B, N); ed: strain from the delayed sound (C, B, N)
            hd = (m_.reshape(C * B, 3 * N) @ T0.T).reshape(C, B, N, 3) * Dc[:, None, None, None]
            s_ = m_[..., 2] ** 2
            est = kst[:, None, None] * ((s_ - 1.0) @ Sst.T)
            hx = hd[..., 0] + 0.3 * min(tau / 50.0, 1.0) * d45[0]
            hy = hd[..., 1]
            hz = hd[..., 2] + 0.3 * min(tau / 50.0, 1.0) * d45[2] + (kh - ep[None] - ed - est) * m_[..., 2]
            mx, my, mz = m_[..., 0], m_[..., 1], m_[..., 2]
            cx, cy, cz = my * hz - mz * hy, mz * hx - mx * hz, mx * hy - my * hx
            dx, dy, dz = my * cz - mz * cy, mz * cx - mx * cz, mx * cy - my * cx
            return -np.stack([cx + 0.1 * dx, cy + 0.1 * dy, cz + 0.1 * dz], axis=-1) / 1.01
        smean = np.zeros((n + 1, C, B))
        s_prev = m[..., 2] ** 2
        s_now = s_prev.copy()
        smean[0] = s_now.mean(axis=2)
        ring = np.zeros((Rr, N, len(dyn) * B)) if dyn else None
        ringf = np.zeros((Rr, N, len(dyn) * B)) if dyn else None      # s'' smoothed over the ball's spread
        def e_dyn(j):
            ed = np.zeros((C, B, N))
            if dyn:
                gat = ringf[(j - Dl) % Rr, Jx]                        # (N, N, len(dyn) B)
                e_ = np.einsum("ij,ijx->ix", G, gat)
                for wk, dk in zip(wself, dself):                     # the grain's own sound, over the grain
                    e_ += wk * ring[(j - dk) % Rr]
                e_ = e_.reshape(N, len(dyn), B).transpose(1, 2, 0)
                ed[dyn] = kdy[:, None, None] * e_
            return ed
        e0 = e_dyn(0)
        sign_rest = None
        for k in range(n):
            tau = k * dt
            e1 = e_dyn(k + 1)
            eh = 0.5 * (e0 + e1)
            p0 = Amp[:, None] * E_unit[None, :, 2 * k]
            p1 = Amp[:, None] * E_unit[None, :, 2 * k + 1]
            p2 = Amp[:, None] * E_unit[None, :, 2 * k + 2]
            k1 = rhs(m, p0, e0, tau); k2 = rhs(m + dt / 2 * k1, p1, eh, tau + dt / 2); k3 = rhs(m + dt / 2 * k2, p1, eh, tau + dt / 2); k4 = rhs(m + dt * k3, p2, e1, tau + dt)
            m = m + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            m /= np.linalg.norm(m, axis=-1)[..., None]
            s_next = m[..., 2] ** 2
            smean[k + 1] = s_next.mean(axis=2)
            if dyn and k >= 1:
                sdd = (s_next - 2 * s_now + s_prev) / dt ** 2       # s'' at step k
                ring[k % Rr] = sdd[dyn].transpose(2, 0, 1).reshape(N, -1)
                if k >= Mf:                                           # smoothed s'' centred at step k - Mf
                    ringf[(k - Mf) % Rr] = np.tensordot(gfil, ring[np.arange(k - 2 * Mf, k + 1) % Rr], axes=(0, 0))
            s_prev, s_now = s_now, s_next
            e0 = e1
            if k + 1 == i_rest:
                sign_rest = np.sign(m[..., 2]).copy()
        return np.sign(m[..., 2]), sign_rest, start_sign, smean, dist

    def pairs(P, a):
        r = P[:, None, :] - P[None, :, :]
        dist = np.linalg.norm(r, axis=2)
        iu = np.triu_indices(len(P), 1)
        near = dist[iu] < 1.25 * a
        cz = np.abs(r[..., 2][iu]) / dist[iu]
        return iu, near & (cz > 0.8), near & (cz < 0.3)

    def report(title, P, a, rows, cfgs, out):
        sgn, s_rest, s0, smean, _ = out
        N = len(P)
        iu, endp, sidep = pairs(P, a)
        lab = [r_[0] for r_ in rows]
        iw = [i for i, r_ in enumerate(rows) if r_[0] == "write"]
        A = np.array([rows[i][1] for i in iw])
        o = np.argsort(A)
        iw, A = [iw[i] for i in o], A[o]
        res = {}
        print(title)
        print("    coupling                           | no pulse: up turned, down back up | writes: first turned, half, all at | full write 0.667: turned of N, opposite pairs side / end | read 0.2 dip up, down, ratio, changed | read 0.3 dip up, down, ratio, changed | half left alone: down at end / changed: random, lower z, x < 0")
        for c, cf in enumerate(cfgs):
            g = lambda name, amp=None: [i for i, r_ in enumerate(rows) if r_[0] == name and (amp is None or abs(r_[1] - amp) < 1e-9)][0]
            idn = [i for i, r_ in enumerate(rows) if r_[0] == "none" and r_[2] == "down"][0]
            iu_ = [i for i, r_ in enumerate(rows) if r_[0] == "none" and r_[2] == "up"][0]
            up_turned = int((sgn[c, iu_] < 0).sum())
            down_back = int((sgn[c, idn] > 0).sum())
            fr = np.array([(sgn[c, i] < 0).mean() for i in iw])
            first = A[np.flatnonzero(fr > (sgn[c, iu_] < 0).mean())[0]] if np.any(fr > (sgn[c, iu_] < 0).mean()) else np.nan
            half = A[np.flatnonzero(fr >= 0.5)[0]] if np.any(fr >= 0.5) else np.nan
            allA = A[np.flatnonzero(fr >= 1.0)[0]] if np.any(fr >= 1.0) else np.nan
            ifw = g("full write")
            sf = sgn[c, ifw]
            opp = (sf[iu[0]] != sf[iu[1]])
            side_opp = opp[sidep].mean() if sidep.any() else np.nan
            end_opp = opp[endp].mean() if endp.any() else np.nan
            reads = []
            for st in read_strengths:
                dd = []
                ch = 0
                for start in ("up", "down"):
                    ir = [i for i, r_ in enumerate(rows) if r_[0] == "read" and abs(r_[1] - st) < 1e-9 and r_[2] == start][0]
                    sm = smean[:, c, ir]
                    dd.append(sm[i_rest] - sm[i_win[0]:i_win[1]].min())
                    ch += int((sgn[c, ir] != s_rest[c, ir]).sum())
                reads.append((dd[0], dd[1], dd[0] / dd[1] if dd[1] > 0 else np.nan, ch))
            halves = []
            for st in [s_ for s_ in starts if s_.startswith("half")]:
                ih = [i for i, r_ in enumerate(rows) if r_[0] == "none" and r_[2] == st][0]
                halves.append((int((sgn[c, ih] < 0).sum()), int((sgn[c, ih] != s0[c, ih]).sum())))
            print(f"    {cf[0]:34s} | {up_turned:3d} {down_back:3d}                           | {first:.2f} {half:.2f} {allA:.2f}                      | {int((sf < 0).sum()):3d} of {N}  {side_opp:.2f} / {end_opp:.2f}                     | "
                  + " | ".join(f"{d0:.4f} {d1:.4f} {q_:5.2f} {ch_:2d}" for d0, d1, q_, ch_ in reads) + "           | "
                  + "  ".join(f"{h0:2d}/{h1:2d}" for h0, h1 in halves), flush=True)
            ext = np.max(np.abs(P), axis=0)
            on_z = np.abs(np.abs(P[:, 2]) - ext[2]) < 1e-9
            on_side = (np.abs(np.abs(P[:, 0]) - ext[0]) < 1e-9) | (np.abs(np.abs(P[:, 1]) - ext[1]) < 1e-9)
            left = sf > 0
            where = f"top or bottom layer {int((left & on_z).sum())}, other outer grains {int((left & on_side & ~on_z).sum())}, inside {int((left & ~on_side & ~on_z).sum())}" if kind_now[0] == "cube" else f"{int(left.sum())}"
            print(f"        turned at each strength: " + ", ".join(f"{a_:.2f}: {int(round(f_ * N))}" for a_, f_ in zip(A, fr)) + f";  left standing after the full write: {where}", flush=True)
            res[cf[0]] = dict(up_turned=up_turned, down_back=down_back, first=first, half=half, all=allA, full_turned=int((sf < 0).sum()), side_opp=side_opp, end_opp=end_opp, reads=reads, halves=halves)
        return res

    rows = [("write", A_, "up") for A_ in amps] + [("full write", full, "up")]
    rows += [("read", st, sd) for st in read_strengths for sd in ("up", "down")]
    rows += [("none", 0.0, sd) for sd in starts]
    print(f"H166 part {part}: dt {dt}, pulses {W:g} wide, clump side {size} widths, hold spread {spread}, {after:g} time units after the pulse; {n} steps")
    print("material: M_s / B_k, kappa, and at f = 0.05, 0.15, 0.3, 0.5: dipole number D = (M_s/B_k) f / (4 pi), whole clump q = kappa f size^3")
    for name, ratio, kap in mats:
        print(f"    {name:18s} {ratio:6.1f} {kap:7.3f}   D: " + ", ".join(f"{ratio * f_ / (4 * np.pi):.3f}" for f_ in (0.05, 0.15, 0.3, 0.5)) + "   q: " + ", ".join(f"{kap * f_ * size ** 3:.3f}" for f_ in (0.05, 0.15, 0.3, 0.5)), flush=True)
    allres = {}
    kind_now = [None]
    for seed in seeds:
        rng = np.random.default_rng(seed)
        T = 0.25 + 0.5 * rng.random(3)
        if part in ("dipole", "check"):
            for kind, N in shapes:
                P, a, d = clump(kind, N, f_random, rng)
                holds = np.clip(1 + spread * rng.standard_normal(N), 0.8, 1.2)
                E_unit = on_grid(field(T[None] + w * P, T))
                share = E_unit.max(axis=1)
                cfgs = [(f"D = {D_:g}", D_, 0.0, 0.0) for D_ in dips]
                t0 = time.time()
                kind_now[0] = kind
                out = run(P, a, holds, E_unit, rows, cfgs, np.random.default_rng(seed + 1), f_random)
                dmin = np.min(out[4])
                allres[(seed, kind, N)] = report(f"set {seed}, {kind} of {N} (closest pair {dmin / a:.2f} a, a = {a:.3f} widths; the write leaves {share.min():.3f} to {share.max():.3f} of the sum at the grains; {time.time() - t0:.0f} s)", P, a, rows, cfgs, out)
        if part == "materials":
            for kind in kinds:
                for f in fills:
                    if kind == "random" and f not in random_fills:
                        continue
                    P, a, d = clump(kind, 64, f, rng)
                    holds = np.clip(1 + spread * rng.standard_normal(64), 0.8, 1.2)
                    E_unit = on_grid(field(T[None] + w * P, T))
                    cfgs = [("independent", 0.0, 0.0, 0.0)]
                    for name, ratio, kap in mats:
                        D_ = ratio * f / (4 * np.pi)
                        cfgs += [(f"{name}: magnets", D_, 0.0, 0.0), (f"{name}: sound", 0.0, kap * f, 0.0), (f"{name}: both", D_, kap * f, 0.0)]
                        if name == "Terfenol-D 0.1 T":
                            cfgs += [(f"{name}: both, lasting +", D_, kap * f, kap * f / (4 * np.pi)), (f"{name}: both, lasting -", D_, kap * f, -kap * f / (4 * np.pi))]
                    t0 = time.time()
                    kind_now[0] = kind
                    out = run(P, a, holds, E_unit, rows, cfgs, np.random.default_rng(seed + 1), f)
                    dmin = np.min(out[4])
                    allres[(seed, kind, f)] = report(f"set {seed}, {kind} of 64, f = {f} (closest pair {dmin / a:.2f} a; {time.time() - t0:.0f} s)", P, a, rows, cfgs, out)
    return allres


def writing_and_reading_together(spacings=(3.0, 4.0, 8.0), kinds=((1.0, 3, 60), (1.0, 6, 60), (3.0, 2, 50)), seeds=(167, 15),
                                 qs=(1.0, 0.0), dt=0.05, rec=10, n_off=141, procs=2, coupled=False):
    """H167: writing and reading in the same stream. H127 wrote, read, erased and read again, but
    one step after the other; H158 to H160 read in streams with nothing written. Here writes and
    reads take turns in one stream on the same block. Cells on a 5 x 5 x 5 lattice (H158) with the
    spacing a = 3 and 4 pulse widths (H156's spacings for a stream) and 8 (far apart), in the middle
    of the block of H115 (98 senders), one grain to a cell, random bits (written = down), the steady
    field 0.3 at 45 degrees on all the time (it turns an empty grain down where the hold falls
    under 0.6). The stream is a row of slots, one every `slot` pulse lengths; every `every`-th slot
    is a write (full sum lowering the hold by 0.667, H121) to an empty cell, the others are reads
    at the strength 0.2 (H123). Three streams: slots 1 apart with every 3rd a write (a write every
    3 pulse lengths, two reads between), slots 1 apart with every 6th a write, and slots 3 apart
    with every 2nd a write (a write every 6, a read 3 after each). Every other write is followed,
    in the next read slot, by a read of the cell just written (1 pulse length after it in the first
    two streams, 3 in the third); the other reads go to cells not written in the stream, each once.
    The same reads with the write slots left empty are the control. A turning grain is a burst of
    sound (H157): a clump with q = kappa V / width^3 lowers the hold of a grain rho widths away by
    q W^2 s''(tau - rho W) / (4 pi rho); the bursts of the cells written are laid onto every other
    grain (q = 1, the clump that H161 needs to be heard through heat, and q = 0). The listeners, each
    both ways (the sound as it comes, s'', and summed twice, s; H158): the plain one (H123: the quiet
    answer, a level and a slope, the line halfway); the plain one with the sound of the cells it
    wrote taken away (as its model of a written grain gives it); the one who knows what was sent
    and takes the cell alone (H132); the same with the written cells' sound taken away; the same
    with the other cells counted in, at one half and then twice as read (the cells not read in the
    stream stay at one half); and, as a floor, one told all the other cells. A cell written before
    its read is read against two models: as written, and as it would be had its own write not
    reached it (a grain at the same place with that one pulse left out).
    Predictions, written before the run.
    (a1) The writes spoil the reads around them for the listener who knows what was sent and takes
    the cell alone: as it comes, with a write every 3 pulse lengths, it misreads at least 5 % of the
    reads at 3 and at 4 widths where the control misreads at most 1 %; far apart (8 widths) under
    half as many misreads as at 3 widths. Summed twice it is spoiled more than as it comes.
    (a2) Taking the written cells' sound away cures it: that listener is within one misread of its
    control in every stream, as it comes; with the others counted in and two rounds every read is
    right as it comes in every stream (as in H158), at every spacing.
    (a3) The plain listener as it comes is worse with the writes than in the control by at least 5
    points of a hundred at 3 widths with a write every 3 pulse lengths; with the written cells'
    sound taken away it comes back to within 3 points of the control.
    (b1) With q = 0 the writes alone turn at most 2 unwritten cells a stream at 3 widths and none at
    4 and 8; the reads add none at 4 and 8 widths and at most 1 a stream at 3. The largest lowering
    of a hold at a cell not written in the stream, writes alone: 0.30 to 0.42 at 3 widths with a
    write every 3 pulse lengths; with the reads added it rises by 0.02 to 0.10. Reads alone: under
    0.35 everywhere (H158: 0.30 to 0.32 at 3 and 4 widths with a read every pulse length).
    (b2) With q = 1 the bursts turn no neighbour at 4 and 8 widths, and at 3 widths at most 1 a
    stream (H157: a burst alone needs q = 1.78 at 3 widths); no written cell is turned back.
    (c) Every write turns its cell, in every stream. A read just after the write of the same cell
    sees it written: the listener who knows reads all of them as written, both ways; the plain
    listener as it comes reads at least 3 in 4 of those 1 pulse length after the write as written
    (the grain may still ring) and all of those 3 pulse lengths after.
    After the run (the predictions above are as written before it): the bursts of the written cells
    are now made to agree with the targets' own turning in four rounds (the first version took one;
    at 3 and 4 widths with q = 1 the rounds do not settle, see H167). Added after the first runs,
    to find causes: the listener of two rounds told the cells not read in the stream; the plain
    listener on the cell's own sound alone, and with the cell's own sound put back to the quiet
    answer; and the option `coupled` (grains only, every grain a source of bursts, stepped in time).
    An independent check showed the `coupled` model to be faulty, not physical: it
    runs away on a quiet lattice with nothing written, its growth about doubles each time the time
    step is halved (q = 0.1 at dt = 0.025 turns 53 and 46 cells), the grains pass high frequencies
    with no cut-off, and each sender's radiation damping (about 22 times a neighbour's term at 3
    widths) is missing. Its counts, and those of the q = 1 runs whose rounds did not settle (3 and
    4 widths), are not results about bursts. The option is kept to show the fault.
    Command line: spacings, then optionally q values after a '/', e.g. `3 4 / 1`; `kind=`, `seed=`,
    `dt=`, `rec=`, `n_off=` for the checks; `coupled`; `small` for a short check of the code."""
    a_ = sys.argv[1:] if sys.argv[0].endswith("h167_code.py") else sys.argv[2:] if len(sys.argv) > 1 and sys.argv[1] == "writing_and_reading_together" else None
    if a_:
        if "coupled" in a_:
            a_.remove("coupled"); coupled = True
        if "small" in a_:                                            # a short check of the code
            a_.remove("small")
            kinds, seeds, procs = ((1.0, 3, 9),), seeds[:1], 1
        for kv in [x for x in a_ if "=" in x]:                      # checks of the numerical settings: dt=, rec=, n_off=, kind=
            a_.remove(kv)
            k_, v_ = kv.split("=")
            if k_ == "dt":
                dt = float(v_)
            elif k_ == "rec":
                rec = int(v_)
            elif k_ == "n_off":
                n_off = int(v_)
            elif k_ == "kind":
                kinds = (kinds[int(v_)],)
            elif k_ == "seed":
                seeds = (int(v_),)
        if "/" in a_:
            qs = tuple(float(x) for x in a_[a_.index("/") + 1:])
            a_ = a_[:a_.index("/")]
        if a_:
            spacings = tuple(float(x) for x in a_)
    import multiprocessing as mp
    g_ = np.linspace(0, 1, 5)
    S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
    N, w, W, full, strength = len(S), 0.01, 10.0, 0.4 / 0.6, 0.2
    scale, step = W / w, w / 5
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    d45 = np.array([np.sin(np.pi / 4), 0.0, -np.cos(np.pi / 4)])
    off = np.linspace(-3 * w, 4 * w, n_off)
    win = np.arange(int(round(15 * w / step)) + 1)
    ii = np.array([[a_, b_, c_] for a_ in range(-2, 3) for b_ in range(-2, 3) for c_ in range(-2, 3)])
    nc = len(ii)

    def follow(E, up, tt, B=None, r=rec):
        # E: lowering of the hold on the grid tt (rows: grains); B: the bursts, on half steps from tau = 0
        m = np.where(up[:, None], 1.0, -1.0) * np.tile([1e-3, 0.0, 1.0], (len(up), 1)) / np.sqrt(1 + 1e-6)
        most = np.zeros(len(up))
        def rhs(m_, tau):
            nonlocal most
            x = (tau - 60.0) / scale / step
            i = int(np.clip(np.floor(x), 0, len(tt) - 2))
            f = min(max(x - i, 0.0), 1.0)
            e = (1 - f) * E[:, i] + f * E[:, i + 1] if x >= 0 else 0.0 * E[:, 0]
            if B is not None:
                e = e + B[:, min(int(round(tau / (dt / 2))), B.shape[1] - 1)]
            most = np.maximum(most, e)
            h = 0.3 * min(tau / 50.0, 1.0) * d45[None] + np.stack([0 * m_[:, 2], 0 * m_[:, 2], (1 - e) * m_[:, 2]], axis=1)
            mxh = np.cross(m_, h)
            return -(mxh + 0.1 * np.cross(m_, mxh)) / 1.01
        out, taus, rest = [], [], None
        for k in range(n_steps(tt)):
            tau = k * dt
            if tau >= 60.0 - 1e-9 and rest is None:
                rest = m[:, 2] ** 2
            if rest is not None and k % r == 0:
                out.append(m[:, 2] ** 2 - rest); taus.append(tau)
            k1 = rhs(m, tau); k2 = rhs(m + dt / 2 * k1, tau + dt / 2); k3 = rhs(m + dt / 2 * k2, tau + dt / 2); k4 = rhs(m + dt * k3, tau + dt)
            m = m + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            m /= np.linalg.norm(m, axis=1)[:, None]
        taus = np.array(taus)
        return m[:, 2], np.array(out).T, tt[0] + (taus - 60.0) / scale, most
    n_steps = lambda tt: int((60.0 + (tt[-1] - tt[0]) * scale + 100.0) / dt)

    def follow_coupled(E, up, tt, P, q):
        # added after the first runs: every grain a source of bursts for every other, stepped in time
        # (the delays rho W are 30 time units or more, so what a grain sends is known before it arrives)
        nst, n = n_steps(tt), len(up)
        rho = np.linalg.norm(P[:, None] - P[None], axis=2) / w
        C = np.where(rho > 0, q * W * W / (4 * np.pi * np.where(rho > 0, rho, 1.0)), 0.0)
        D = rho * W
        Hh = np.zeros((nst + 2, n))
        col = np.broadcast_to(np.arange(n)[None], (n, n))
        k60 = int(np.ceil(60.0 / dt)) + 1
        m = np.where(up[:, None], 1.0, -1.0) * np.tile([1e-3, 0.0, 1.0], (n, 1)) / np.sqrt(1 + 1e-6)
        most = np.zeros(n)
        def burst(tau, k):
            jj = np.rint((tau - D) / dt).astype(int)
            ok = (jj - 1 >= k60) & (jj + 1 <= k) & (rho > 0)
            jc = np.clip(jj, 1, k - 1 if k > 1 else 1)
            s2 = (Hh[jc + 1, col] - 2 * Hh[jc, col] + Hh[jc - 1, col]) / dt ** 2
            return np.sum(np.where(ok, C * s2, 0.0), axis=1)
        def rhs(m_, tau, eb):
            nonlocal most
            x = (tau - 60.0) / scale / step
            i = int(np.clip(np.floor(x), 0, len(tt) - 2))
            f = min(max(x - i, 0.0), 1.0)
            e = ((1 - f) * E[:, i] + f * E[:, i + 1] if x >= 0 else 0.0 * E[:, 0]) + eb
            most = np.maximum(most, e)
            h = 0.3 * min(tau / 50.0, 1.0) * d45[None] + np.stack([0 * m_[:, 2], 0 * m_[:, 2], (1 - e) * m_[:, 2]], axis=1)
            mxh = np.cross(m_, h)
            return -(mxh + 0.1 * np.cross(m_, mxh)) / 1.01
        for k in range(nst):
            tau = k * dt
            Hh[k] = m[:, 2] ** 2
            if k > k60 + 2:
                b0, b1, b2 = burst(tau, k), burst(tau + dt / 2, k), burst(tau + dt, k)
            else:
                b0 = b1 = b2 = 0.0
            k1 = rhs(m, tau, b0); k2 = rhs(m + dt / 2 * k1, tau + dt / 2, b1); k3 = rhs(m + dt / 2 * k2, tau + dt / 2, b1); k4 = rhs(m + dt * k3, tau + dt, b2)
            m = m + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            m /= np.linalg.norm(m, axis=1)[:, None]
        return m[:, 2], most

    def field(dPr, dPc, ev_c, ev_t, ev_a, tt):                      # each pulse laid onto the time grid (H131)
        E = np.zeros((len(dPr), len(tt)))
        if len(ev_c) == 0:
            return E
        for p in range(len(dPr)):
            arr = ((ev_t[:, None] - dPc[ev_c]) + dPr[p][None]).ravel()
            amp = (ev_a[:, None] * dPc[ev_c] / dPr[p][None]).ravel()
            idx = np.floor((arr - 8 * w - tt[0]) / step).astype(int)[:, None] + win[None]
            val = amp[:, None] * shape((tt[0] + step * idx - arr[:, None]) / w)
            ok = (idx >= 0) & (idx < len(tt))
            E[p] = np.bincount(idx[ok], weights=val[ok], minlength=len(tt))
        return E / N

    def heard_from(dPr, dPk, t_r, s, ts):                            # (rows, window): what each row sends into the focus k at t_r
        norm = np.sum(1 / dPk)
        taus = t_r + off
        return np.stack([np.sum(np.interp(taus[:, None] + dPk[None] - dPr[p][None], ts, s[p], left=0.0, right=0.0) / dPr[p][None], axis=1) / norm for p in range(len(dPr))])

    d2 = lambda A: (A[..., 2:] - 2 * A[..., 1:-1] + A[..., :-2]) / (off[1] - off[0]) ** 2 * w * w / W ** 2
    tt0 = np.arange(-8 * w, 16 * w, step)
    _, sq, tsq, _ = follow(np.tile(strength * shape(tt0 / w), (2, 1)), np.array([True, False]), tt0)
    tmpl, tdn = np.interp(off, tsq, sq[0]), np.interp(off, tsq, sq[1])
    ways = {}
    for wname, f in (("as it comes", d2), ("summed twice", lambda A: A)):
        tu, td = f(tmpl), f(tdn)
        o = off[:len(tu)] if wname == "summed twice" else off[1:-1]
        X = np.stack([tu, np.ones(len(tu)), (o - o.mean()) / w], axis=1)
        ways[wname] = (f, X, 0.5 * (1 + float(np.linalg.lstsq(X, td, rcond=None)[0][0])))
    names = ("plain", "plain, writes away", "knows, cell alone", "knows, writes away", "others at 1/2", "two rounds", "told the others", "two rounds, unread told", "plain, own sound only", "plain, own sound made quiet")

    def job(a, kind, seed):
        slot, every, n_slots = kind
        rng = np.random.default_rng([seed, int(a * 10), int(slot), every])
        centre = 0.42 + 0.16 * rng.random(3)
        P = centre[None] + a * w * ii
        dP = np.linalg.norm(P[:, None, :] - S[None], axis=2)
        bits = rng.integers(0, 2, nc).astype(bool)                   # True: written (down)
        t_slot = 2.0 + slot * w * np.arange(n_slots)
        is_w = np.arange(n_slots) % every == every - 1
        wslots, rslots = np.flatnonzero(is_w), np.flatnonzero(~is_w)
        targets = rng.choice(np.flatnonzero(~bits), len(wslots), replace=False)
        rcell = -np.ones(len(rslots), int)
        raw = np.zeros(len(rslots), bool)
        for j, sl in enumerate(wslots[::2]):                         # every other write: the next read slot reads that cell
            nxt = np.flatnonzero(rslots > sl)
            if len(nxt):
                rcell[nxt[0]] = targets[2 * j]; raw[nxt[0]] = True
        free = rng.permutation(np.setdiff1d(np.arange(nc), targets))
        rcell[rcell < 0] = free[:int((rcell < 0).sum())]
        t_r, t_w = t_slot[rslots], t_slot[wslots]
        t_wcell = dict(zip(targets.tolist(), t_w.tolist()))
        down_at = np.array([bits[k] or (k in t_wcell and t_wcell[k] < t_r[j]) for j, k in enumerate(rcell)])
        ghosts = [k for j, k in enumerate(rcell) if raw[j]]          # the cells read after their own write
        gidx = {k: nc + i for i, k in enumerate(ghosts)}
        dPr = np.concatenate([dP, dP[ghosts]]) if ghosts else dP
        maxd = float(np.max(np.linalg.norm(P[:, None] - P[None], axis=2)))
        tt = np.arange(t_slot[0] - maxd - 0.1, t_slot[-1] + maxd + 0.12, step)
        n_half = 2 * n_steps(tt) + 2
        tau_half = 0.5 * dt * np.arange(n_half)
        own_w = lambda k: full * shape((tt - t_wcell[k]) / w)
        def fields(with_w, with_r):
            ev_c = np.concatenate([targets if with_w else [], rcell if with_r else []]).astype(int)
            ev_t = np.concatenate([t_w if with_w else [], t_r if with_r else []])
            ev_a = np.concatenate([full * np.ones(len(targets) if with_w else 0), strength * np.ones(len(rcell) if with_r else 0)])
            E = field(dPr, dP, ev_c, ev_t, ev_a, tt)
            if with_w:
                for k in ghosts:
                    E[gidx[k]] -= own_w(k)
            return E
        Pr = np.concatenate([P, P[ghosts]]) if ghosts else P
        def lay(b, tb, rows, q):                                     # the bursts b (targets, times tb) laid onto the rows
            B = np.zeros((len(rows), n_half), np.float32)
            for p_i, p in enumerate(targets):
                rho = np.linalg.norm(Pr[rows] - P[p][None], axis=1) / w
                for g in range(len(rows)):
                    if rho[g] < 1e-9:                                # itself (and its ghost: the ghost is the cell unwritten)
                        continue
                    B[g] += (q * W * W / (4 * np.pi * rho[g]) * np.interp(tau_half - rho[g] * W, tb, b[p_i], left=0.0, right=0.0)).astype(np.float32)
            return B
        def bursts(E, q, rounds=4):                                  # the written cells' bursts on every row (H157), the
            if q == 0:                                               # targets' own turning made to agree with the others' bursts
                return None, None
            Bt, prev, change = None, None, []
            for _ in range(rounds):
                _, s1, t1, _ = follow(E[targets], np.ones(len(targets), bool), tt, Bt, r=1)
                if prev is not None:
                    change.append(float(np.max(np.abs(s1 - prev))))
                prev = s1
                b = np.zeros_like(s1)
                b[:, 1:-1] = (s1[:, 2:] - 2 * s1[:, 1:-1] + s1[:, :-2]) / dt ** 2
                tb = 60.0 + (t1 - tt[0]) * scale
                Bt = lay(b, tb, targets, q)
            return lay(b, tb, np.arange(len(dPr)), q), (s1, t1, change)
        def listen(Hu, Hd, Hg, Wset, truth, wname):
            f, X, line = ways[wname]
            Fu, Fd, Fg = f(Hu), f(Hd), f(Hg)
            nr = len(rcell)
            start_up = ~bits
            parts = np.where(start_up[None, :, None], Fu, Fd)
            heard = parts.sum(axis=1)
            wsum = np.array([sum((Fu[j, p] for p in Wset if p != rcell[j]), np.zeros(Fu.shape[2])) for j in range(nr)])
            fit = lambda y: np.linalg.lstsq(X, y, rcond=None)[0][0]
            def models(j):
                k = rcell[j]
                if k in Wset and t_wcell[k] < t_r[j]:
                    return Fg[j], Fu[j, k]                           # unwritten (own write left out), written
                return Fu[j, k], Fd[j, k]
            def read(j, others):
                U, D = models(j)
                Xk = np.stack([U - D, X[:, 1], X[:, 2]], axis=1)
                return np.linalg.lstsq(Xk, heard[j] - D - others, rcond=None)[0][0]
            read_cells = set(rcell.tolist())
            def others_est(j, est):                                  # est: dict cell -> up (read cells only)
                k, tot = rcell[j], wsum[j].copy()
                for p in range(nc):
                    if p == k or p in Wset:
                        continue
                    if p in est:
                        tot += Fu[j, p] if est[p] else Fd[j, p]
                    else:
                        tot += 0.5 * (Fu[j, p] + Fd[j, p])
                return tot
            sh = {n_: np.zeros(nr) for n_ in names}
            for j in range(nr):
                sh["plain"][j] = fit(heard[j])
                sh["plain, writes away"][j] = fit(heard[j] - wsum[j])
                sh["knows, cell alone"][j] = read(j, 0.0)
                sh["knows, writes away"][j] = read(j, wsum[j])
                sh["others at 1/2"][j] = read(j, others_est(j, {}))
                k = rcell[j]
                told = parts[j].sum(axis=0) - parts[j, k]
                sh["told the others"][j] = read(j, told)
            up_of = lambda vals: {rcell[j]: bool(vals[j] > 0.5) for j in range(nr) if rcell[j] not in Wset}
            est = up_of(sh["others at 1/2"])
            for _ in range(2):
                vals = np.array([read(j, others_est(j, est)) for j in range(nr)])
                est = up_of(vals)
            sh["two rounds"] = vals
            unread = {p: bool(~bits[p]) for p in range(nc) if p not in read_cells and p not in Wset}    # added after the first runs
            est = up_of(sh["others at 1/2"]); est.update(unread)
            for _ in range(2):
                vals = np.array([read(j, others_est(j, est)) for j in range(nr)])
                est = up_of(vals); est.update(unread)
            sh["two rounds, unread told"] = vals
            qd = f(tdn)                                              # added after the first runs: where the plain listener's misreads come from
            for j in range(nr):
                own = parts[j, rcell[j]]
                sh["plain, own sound only"][j] = fit(own)
                sh["plain, own sound made quiet"][j] = fit(heard[j] - own + (qd if truth[j] else X[:, 0]))
            res = {}
            for n_ in names:
                said_up = sh[n_] > (line if n_.startswith("plain") else 0.5)
                res[n_] = said_up == ~truth
            return res, sh
        out = dict(a=a, kind=kind, seed=seed, n_reads=len(rcell), n_raw=int(raw.sum()), n_w=len(targets), raw=raw, down_at=down_at,
                   gap_slots=np.array([np.min(np.abs(t_w[targets != rcell[j]] - t_r[j])) / w for j in range(len(rcell))]))
        if coupled:                                                  # grains only, every grain a source (added after the first runs)
            notw = np.ones(nc, bool); notw[targets] = False
            out["coupled"] = {}
            for q in qs:
                for lab, ww, rr in (("writes and reads", True, True),):
                    mz, most = follow_coupled(fields(ww, rr)[:nc], ~bits, tt, P, q)
                    out["coupled"][(q, lab)] = (int((mz[targets] < 0).sum()), int(((mz < 0) != bits)[notw].sum()), int((bits & (mz > 0)).sum()), float(most[notw].max()))
            return out
        # the control: the reads alone, the write slots left empty
        E = fields(False, True)
        mz_u, s_u, ts, most_u = follow(E, np.ones(len(dPr), bool), tt)
        mz_d, s_d, _, most_d = follow(E, np.zeros(len(dPr), bool), tt)
        Hu = np.stack([heard_from(dP, dP[k], t_r[j], s_u, ts) for j, k in enumerate(rcell)])
        Hd = np.stack([heard_from(dP, dP[k], t_r[j], s_d, ts) for j, k in enumerate(rcell)])
        fin = np.where(bits, mz_d[:nc], mz_u[:nc])
        notw = np.ones(nc, bool); notw[targets] = False
        out["control"] = dict(turned=int(((fin < 0) != bits).sum()), most=float(np.max(np.where(bits, most_d[:nc], most_u[:nc])[notw])),
                              res={wn: listen(Hu, Hd, Hu[:, 0], set(), bits[rcell], wn) for wn in ways})
        for q in qs:
            r_ = {}
            # writes alone
            E = fields(True, False)
            B, _ = bursts(E, q)
            mz_w, _, _, most_w = follow(E, ~np.concatenate([bits, np.zeros(len(ghosts), bool)]), tt, B)
            r_["w_turned"] = int(((mz_w[:nc] < 0) != bits)[notw].sum())
            r_["w_targets"] = int((mz_w[targets] < 0).sum())
            r_["w_back"] = int((bits & (mz_w[:nc] > 0)).sum())
            r_["w_most"] = float(np.max(most_w[:nc][notw]))
            # writes and reads
            E = fields(True, True)
            B, s1 = bursts(E, q)
            mz_u, s_u, ts, most_u = follow(E, np.ones(len(dPr), bool), tt, B)
            mz_d, s_d, _, most_d = follow(E, np.zeros(len(dPr), bool), tt, B)
            if q != 0:                                               # the targets' own turning with the others' bursts on, against without
                r_["burst_change"] = float(np.max(np.abs(s_u[targets] - np.stack([np.interp(ts, s1[1], row) for row in s1[0]]))))
                r_["burst_rounds"] = s1[2]
            fin = np.where(bits, mz_d[:nc], mz_u[:nc])
            r_["turned"] = int(((fin < 0) != bits)[notw].sum())
            r_["turned_cells"] = [int(c) for c in np.flatnonzero(((fin < 0) != bits) & notw)]
            r_["targets"] = int((fin[targets] < 0).sum())
            r_["back"] = int((bits & (fin > 0)).sum())
            r_["most"] = float(np.max(np.where(bits, most_d[:nc], most_u[:nc])[notw]))
            r_["ghost_stayed"] = int(sum(mz_u[gidx[k]] > 0 for k in ghosts))
            Hu = np.stack([heard_from(dP, dP[k], t_r[j], s_u, ts) for j, k in enumerate(rcell)])
            Hd = np.stack([heard_from(dP, dP[k], t_r[j], s_d, ts) for j, k in enumerate(rcell)])
            Hg = np.stack([heard_from(dPr[gidx[k]:gidx[k] + 1], dP[k], t_r[j], s_u[gidx[k]:gidx[k] + 1], ts)[0] if k in gidx and raw[j] else np.zeros(len(off))
                           for j, k in enumerate(rcell)])
            r_["res"] = {wn: listen(Hu, Hd, Hg, set(targets.tolist()), down_at, wn) for wn in ways}
            out[q] = r_
        return out

    def worker(jobs_, qu):
        import traceback
        for jb in jobs_:
            try:
                qu.put(job(*jb))
            except Exception:
                qu.put(dict(failed=jb, why=traceback.format_exc()))
    for a in spacings:
        jobs = [(a, kind, seed) for kind in kinds for seed in seeds]
        if procs > 1:
            ctx = mp.get_context("fork")
            qu = ctx.Queue()
            ps = [ctx.Process(target=worker, args=(jobs[i::procs], qu)) for i in range(procs)]
            for p_ in ps:
                p_.start()
            got = [qu.get() for _ in jobs]
            for p_ in ps:
                p_.join()
        else:
            got = [job(*jb) for jb in jobs]
        for o in [o for o in got if "failed" in o]:
            print("job failed:", o["failed"], o["why"])
        got = [o for o in got if "failed" not in o]
        got.sort(key=lambda o: (kinds.index(o["kind"]), seeds.index(o["seed"])))
        for o in got:
            slot, every, n_slots = o["kind"]
            if "coupled" in o:
                for (q, lab), v in o["coupled"].items():
                    print(f"cells {a:g} widths apart; a write every {slot * every:g} pulse lengths, slots {slot:g} apart; set {o['seed']}; every grain a source, q = {q:g}, {lab}: targets turned {v[0]} of {o['n_w']}, other cells turned {v[1]}, written turned back {v[2]}, largest lowering at a cell not written {v[3]:.3f}", flush=True)
                continue
            print(f"cells {a:g} widths apart; slots {slot:g} pulse lengths apart, every {every}th a write (a write every {slot * every:g}); set {o['seed']}: "
                  f"{o['n_w']} writes, {o['n_reads']} reads, of them {o['n_raw']} just after the write of the same cell ({slot:g} pulse lengths after)")
            c = o["control"]
            print(f"    reads alone: unwritten cells turned {c['turned']}, largest lowering of a hold {c['most']:.3f}")
            for q in qs:
                r_ = o[q]
                print(f"    q = {q:g}: writes alone: targets turned {r_['w_targets']} of {o['n_w']}, other cells turned {r_['w_turned']}, written cells turned back {r_['w_back']}, largest lowering at a cell not written {r_['w_most']:.3f}")
                print(f"           writes and reads: targets turned {r_['targets']} of {o['n_w']}, other cells turned {r_['turned']} {r_['turned_cells']}, written turned back {r_['back']}, largest lowering at a cell not written {r_['most']:.3f}"
                      + (f"; the targets' own sound from one round of the bursts to the next changed by at most {', '.join(f'{v:.4f}' for v in r_['burst_rounds'])}, the last against the full run {r_['burst_change']:.4f}" if "burst_change" in r_ else "") + f"; ghosts that stayed up {r_['ghost_stayed']} of {o['n_raw']}")
            gap = o["gap_slots"]
            for wn in ways:
                cres = c["res"][wn][0]
                print(f"    {wn:12s} right of {o['n_reads']}:   " + "   ".join(f"{n_} {int(cres[n_].sum()) if n_ in cres and not n_.endswith('writes away') else '-'}" for n_ in names) + "   (reads alone)")
                for q in qs:
                    res, sh = o[q]["res"][wn]
                    raw_ = o["raw"]
                    print(f"    {'':12s} q = {q:g}:         " + "   ".join(f"{n_} {int(res[n_].sum())}" for n_ in names))
                    print(f"    {'':12s}     just after their own write, read as written: " + ", ".join(f"{n_} {int(res[n_][raw_].sum())} of {int(raw_.sum())}" for n_ in names[:4]))
                    near = (gap <= 1.01) & ~raw_
                    print(f"    {'':12s}     a write of another cell one pulse length away: right " + ", ".join(f"{n_} {int(res[n_][near].sum())} of {int(near.sum())}" for n_ in names[:4]))
                    for n_ in ("knows, cell alone", "knows, writes away", "two rounds"):
                        v, dn = sh[n_], o["down_at"]
                        print(f"    {'':12s}     {n_}: shares of empty cells {v[~dn].min():+.2f} to {v[~dn].max():+.2f}, written {v[dn].min():+.2f} to {v[dn].max():+.2f}")
            sys.stdout.flush()


def burst_from_a_clump(seeds=(168, 17), n_targets=2, n_read=1, widths=(10.0, 30.0), radii=(0.1, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5),
                       shapes=("ball", "cube"), per_radius=(3, 5, 8), fine=(0.5, 1.0, 1.5), rhos=(2.0, 3.0, 4.0), dt=0.05, rec=2,
                       neighbours=True, reading=True, window=(0.05, 5.0), star=False, write_left=True):
    """H168: H157's source law for a clump that is not small against the wavelength. H157 took a
    turning clump as one point: at the distance r it lowers the hold of other grains by
    e = q W^2 s''(tau - rho W) / (4 pi rho), q = kappa V / width^3. H161 then found that reading
    against the block's heat needs q of 0.3 to 1 (a clump 0.27 to 0.96 widths across), and
    flagged that such a clump is not small against the wavelength. Here the clump is many point
    sources, each with its share of q: a ball of radius a (in pulse widths) and a cube of the
    same volume, filled by points on a lattice of spacing a / n (n = 3, 5, 8, for convergence).
    Three ways the points turn: (A) all together, each with the s(t) of the grain at the
    centre; (B) the same s with a delay that follows a pulse sweeping across the clump at the
    speed of sound (along +x; a neighbour at +x lies "ahead", at -x "behind", the others
    "across"); (C) each point a grain of its own, followed in the write (or read) field at its
    own place, as the focused write of 98 senders gives it there (H156's spot). Then (i) a
    neighbouring grain 2, 3, 4 widths from the clump's centre (six directions), and the nearest
    grain of a neighbouring clump of the same size (its near edge, at rho - a), which get what
    the write leaves there and the burst when it arrives (as H157, the q scanned in steps of
    1.33 over the range where the burst's top there is 0.05 to 5); and (ii) the read's answer
    (strength 0.2, H159-H161) at the 98 listeners, the array aimed at the clump's centre: its
    top and its size (root of the sum of squares over the window) as it comes, summed once and
    summed twice, as a share of a point grain's; and at one far listener along +x and along a
    diagonal, against the form factor 3 (sin x - x cos x) / x^3, x = omega W a, which a
    coherent ball has in a scalar wave (sin(x)/x along a cube's axis). Pulse widths 10 and 30.
    Then H161's q for 1 % misread redone with the answer so reduced, the ball's size following
    from q (solid grain), and set against the q at which the clump's burst first turns a
    neighbour.
    A remark made before the run, by hand: for a ball the delays to a point outside it, each
    weighted by one over its distance, fill the same parabola as the delays to a far listener
    (Newton's shell theorem for the retarded sum), so in (A) the burst at a neighbour is the
    point burst times the same form factor, for any rho > a.
    Predictions, written before the run, from estimates by hand (the up grain's answer rings
    near its own frequency 0.73, the burst's top lasts 2.4 time units, k = omega W per width):
    (1) the numerical spectra of the ball (A) at a far listener and at a neighbour agree with
    the form factor within 2 % wherever it is over 0.1; the lattice of n = 5 gives the tops
    within 3 % of n = 8 for a >= 0.25.
    (2) the read's answer at the array, ball, (A), pulse width 10, share of the point grain's
    top left (as it comes; summed once; summed twice): at a = 0.25: 0.5-0.8; 0.7-0.95; 0.85-1.0;
    at a = 0.5: 0.15-0.4; 0.35-0.7; 0.6-0.9; at a = 1: under 0.15; 0.1-0.35; 0.3-0.6. The cube
    within 15 % of the ball of the same volume for a <= 0.5.
    (3) (C) against (A) for the read: within 5 % at a = 0.25, and 0.6 to 1.0 times at a = 1
    (the outer grains get less of the read and lean less).
    (4) the burst at a neighbour 2 widths away, (A): its top falls to half the point's at a
    between 0.1 and 0.2 for the width 10 and is under 0.15 of it at a = 0.5; for the width 30
    already under half at a = 0.1. The first q that turns a neighbour 2 widths away at a = 0.5:
    5 to 20 for the width 10 (point: 1.33), 0.5 to 3 for the width 30 (point: 0.1).
    (5) the longer, lower burst turns a neighbour at a lower top: at a = 0.5, width 10, the
    burst's top at the first turning is 0.35 to 0.6 (point 0.73).
    (6) (B), the neighbour ahead: the sweep keeps the clump in step toward it; at a = 0.5,
    rho = 2 the top keeps over half the point's and the first q is within 2 times H157's; the
    neighbour behind gets less than in (A).
    (7) (C): for a <= 1 every grain of the clump turns, and the first q is within 1.5 times
    that of (A); at a = 1.5 a part of the ball does not turn (H156: nothing past 1.25 widths
    is sure).
    (8) self-consistently (width 10, (C), 1 % misread, 98 listeners, solid ball): Terfenol-D
    at 0.1 T needs q between 3 and 30, a ball of radius 0.8 to 1.5 widths (over 1.6 across,
    so not inside cells 2 widths apart); at 0.01 T within 1.5 times H161's 0.33, a ball of
    radius about 0.2; and in every case the burst falls faster than the answer, so the q needed
    lies below the q that turns a neighbour 3 widths away.
    After the run (not predictions): the burst's sum over the points needs a step a W / n under
    about half a time unit (n = 5 and 8 differed by up to four times with the width 30), so
    star=True adds (A*) and (B*) on such a lattice; write_left=False takes away what the write
    leaves at the neighbour, a check made after wide balls with the width 30 turned neighbours
    at a burst's top of 0.06 to 0.16 (it is what they ride on). The cause of (C)'s larger burst
    (the focused write sweeps the clump, slope -<u> W) is shown by the probe clump_turning_times."""
    import time
    t_start = time.time()
    g_ = np.linspace(0, 1, 5)
    S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
    N, w, full, strength = len(S), 0.01, 0.4 / 0.6, 0.2
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    sn, cs = np.sin(np.pi / 4), np.cos(np.pi / 4)
    dirs = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], float)
    rel = ["ahead", "behind", "across", "across", "across", "across"]
    qgrid = 10.0 ** (-2.0 + np.arange(57) / 8)                        # H157's steps (a factor 1.334), 0.01 to 1000
    tt1 = np.arange(-10 * w, 16 * w, w / 10)
    delta = rec * dt                                                  # the records' spacing (time units)

    def field(P, T):                                                 # the focused pulse's sum at the places P, target T (H157), on tt1
        dT = np.linalg.norm(T[None] - S, axis=1)
        out = np.zeros((len(P), len(tt1)))
        for c0 in range(0, len(P), 64):
            dP = np.linalg.norm(P[c0:c0 + 64, None, :] - S[None], axis=2)
            out[c0:c0 + 64] = np.sum((dT[None] / dP)[:, :, None] * shape((tt1[None, None, :] + dT[None, :, None] - dP[:, :, None]) / w), axis=1) / N
        return out

    def follow(efn, m, n, rec_=0, rec_from=0.0):
        """the grains' equation of motion (H120, H157), fourth-order steps; efn(j): the lowering at half step j;
        m_z^2 recorded every rec_ steps from the time rec_from on, and m_z^2 at tau = 60 (the rest) returned"""
        def rhs(m_, e, tau):
            r = 0.3 * min(tau / 50.0, 1.0)
            hx, hz = r * sn, -r * cs + (1 - e) * m_[:, 2]
            mx, my, mz = m_[:, 0], m_[:, 1], m_[:, 2]
            ax, ay, az = my * hz, mz * hx - mx * hz, -my * hx           # m x h
            bx, by, bz = my * az - mz * ay, mz * ax - mx * az, mx * ay - my * ax
            return -np.stack([ax + 0.1 * bx, ay + 0.1 * by, az + 0.1 * bz], axis=1) / 1.01
        out, rest = [], None
        k_from = (int(round(rec_from / dt)) // max(rec_, 1)) * max(rec_, 1)
        k60 = int(round(60.0 / dt))
        for k in range(n + 1):
            if k == k60:
                rest = m[:, 2] ** 2
            if rec_ and k >= k_from and k % rec_ == 0:
                out.append((m[:, 2] ** 2).astype(np.float32))
            if k == n:
                break
            tau = k * dt
            e0, e1, e2 = efn(2 * k), efn(2 * k + 1), efn(2 * k + 2)
            k1 = rhs(m, e0, tau); k2 = rhs(m + dt / 2 * k1, e1, tau + dt / 2); k3 = rhs(m + dt / 2 * k2, e1, tau + dt / 2); k4 = rhs(m + dt * k3, e2, tau + dt)
            m = m + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            m /= np.linalg.norm(m, axis=1)[:, None]
        return m, (np.array(out).T if rec_ else None), rest, k_from * dt

    def on_tt1(E, scale):                                            # lowering given on tt1, looked up at each half step
        def efn(j):
            x = (0.5 * dt * j - 60.0) / scale + tt1[0]
            i = (x - tt1[0]) / (tt1[1] - tt1[0])
            if i < 0 or i >= len(tt1) - 1:
                return np.zeros(E.shape[0])
            i0 = int(i); f = i - i0
            return (1 - f) * E[:, i0] + f * E[:, i0 + 1]
        return efn

    def points(kind, a, ns):                                         # the clump's points, in pulse widths from its centre
        if kind == "ball":
            g = (np.arange(-ns, ns) + 0.5) * a / ns
            X = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3)
            return X[np.linalg.norm(X, axis=1) <= a]
        L = a * (4 * np.pi / 3) ** (1 / 3)                           # the cube of the ball's volume
        m = max(1, int(round(L * ns / a)))
        g = (np.arange(m) + 0.5) * L / m - L / 2
        return np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3)

    def half_size(kind, a):                                          # how far the clump reaches along an axis
        return a if kind == "ball" else 0.5 * a * (4 * np.pi / 3) ** (1 / 3)

    def spread(sig, d, wts):
        """sum_i wts_i sig_i(t - d_i) on sig's grid (spacing delta, the same start), d_i >= 0 in time units, by straight
        lines between samples; sig one row (shared by all) or one row per point; the result runs on past sig's end"""
        kd = d / delta
        k0 = np.floor(kd).astype(int)
        f = kd - k0
        L = sig.shape[-1]
        if sig.ndim == 1:
            K = np.bincount(k0, wts * (1 - f), minlength=k0.max() + 2) + np.bincount(k0 + 1, wts * f, minlength=k0.max() + 2)
            return np.convolve(sig, K)
        out = np.zeros(L + k0.max() + 2)
        for i in range(len(d)):
            out[k0[i]:k0[i] + L] += wts[i] * (1 - f[i]) * sig[i]
            out[k0[i] + 1:k0[i] + 1 + L] += wts[i] * f[i] * sig[i]
        return out

    def form_factor(kind, a, om, W, along):                          # a coherent clump's factor at one far listener (scalar wave)
        x = np.maximum(om * W * a, 1e-9)
        if kind == "ball":
            return np.where(x > 1e-6, 3 * (np.sin(x) - x * np.cos(x)) / x ** 3, 1.0)
        hl = half_size(kind, a) * om * W
        return np.sinc(hl / np.pi) if along == "+x" else np.sinc(hl / np.sqrt(3) / np.pi) ** 3

    up0 = np.array([1e-3, 0.0, 1.0]) / np.sqrt(1 + 1e-6)
    combos = [(kind, a) for kind in shapes for a in radii]
    sets = [(kind, a, ns) for kind, a in combos for ns in per_radius if ns < 8 or (kind == "ball" and a in fine)]
    ns_use = 5 if 5 in per_radius else per_radius[-1]
    results = {}
    for W in widths:
        scale = W / w
        tau0 = 60.0 + (0.0 - tt1[0]) * scale                           # the moment the pulse tops at the target
        amax = max(radii)
        print(f"===== pulse width {W:g} of the grain's time units; the pulse tops at the target at tau = {tau0:g}; time step {dt}, records every {delta:g}", flush=True)
        # ---------------- (i) the burst at the neighbours ----------------
        if neighbours:
            n_w = int((tau0 + 2 * W + 150.0) / dt)                       # long enough for the turning and the ringing
            n_n = int((tau0 + 2 * W + (max(rhos) + amax + 1) * W + 150.0) / dt)   # and for the burst to reach the farthest neighbour and settle
            tau_half = 0.5 * dt * np.arange(2 * n_n + 1)
            rec_from = tau0 - 2 * W - 45.0
            targets = []
            for seed in seeds:
                rng = np.random.default_rng(seed)
                T_all = 0.25 + 0.5 * rng.random((40, 3))
                targets += [T_all[k] for k in range(n_targets)]
            agg = {}                                                  # (kind, a, way, rho, where, side) -> dict
            convergence, checks, turned_own, fine_pts, star_conv = {}, [], {}, {}, {}
            point_tops = []
            for it, T in enumerate(targets):
                # the grain at the centre (the point source of H157)
                m_t, s0, _, t_rec0 = follow(on_tt1(full * field(T[None], T), scale), up0[None].copy(), n_w, rec_=rec, rec_from=rec_from)
                assert m_t[0, 2] < 0
                s0 = s0[0].astype(float)
                b0 = np.zeros(len(s0)); b0[1:-1] = (s0[2:] - 2 * s0[1:-1] + s0[:-2]) / delta ** 2
                i_top = int(np.argmax(b0))
                point_tops.append(b0.max())
                lo_i, hi_i = max(1, i_top - int(40 / delta)), min(len(b0) - 1, i_top + int(120 / delta))
                t_lo = t_rec0 + lo_i * delta
                bw0 = b0[lo_i:hi_i]
                # (C): every point of every clump followed in the write at its own place
                own = {}
                Xs = [points(kind, a, ns) for kind, a, ns in sets]
                Pall = np.concatenate([T[None] + w * X for X in Xs])
                m_all, s_all, _, _ = follow(on_tt1(full * field(Pall, T), scale), np.tile(up0, (len(Pall), 1)), n_w, rec_=rec, rec_from=rec_from)
                c0 = 0
                for (kind, a, ns), X in zip(sets, Xs):
                    sl = slice(c0, c0 + len(X)); c0 += len(X)
                    s_ = s_all[sl].astype(float)
                    own[(kind, a, ns)] = (X, (s_[:, lo_i + 1:hi_i + 1] - 2 * s_[:, lo_i:hi_i] + s_[:, lo_i - 1:hi_i - 1]) / delta ** 2)
                    tv = turned_own.setdefault((kind, a, ns), [0, 0])
                    tv[0] += int((m_all[sl, 2] < 0).sum()); tv[1] += len(X)
                del s_all
                # neighbour places: grains at rho from the centre, and the near edges of a neighbouring clump of the same size
                places, place_key = [], {}
                for r in rhos:
                    for j in range(6):
                        place_key[("centre", r, j, None)] = len(places); places.append(r * dirs[j])
                for kind, a in combos:
                    hs = half_size(kind, a)
                    for r in rhos:
                        if r - hs > hs:                               # the two clumps apart
                            for j in range(6):
                                place_key[("edge", r, j, (kind, a))] = len(places); places.append((r - hs) * dirs[j])
                places = np.array(places)
                En = full * field(T[None] + w * places, T)
                Ent = np.ascontiguousarray(np.stack([np.interp((tau_half - 60.0) / scale + tt1[0], tt1, row, left=0.0, right=0.0) for row in En]).T.astype(np.float32))
                if not write_left:                                    # a check: the neighbours get the burst only, not what the write leaves there
                    Ent[:] = 0.0
                rows, rowinfo = [], []                                # bursts per unit q on the half steps, and what each is
                def add_row(sig_t0, sig, info):
                    rows.append((np.interp(tau_half, sig_t0 + delta * np.arange(len(sig)), sig, left=0.0, right=0.0) * W * W / (4 * np.pi)).astype(np.float32))
                    rowinfo.append(info)
                for r in rhos:                                        # the point source itself
                    base = np.floor((r * W) / delta) * delta
                    for j in range(6):
                        add_row(t_lo + base, spread(bw0, np.array([r * W - base]), np.array([1.0 / r])), ("point", 0.0, "point", r, "centre", rel[j], place_key[("centre", r, j, None)]))
                for kind, a in combos:
                    X, bo = own[(kind, a, ns_use)]
                    hs = half_size(kind, a)
                    for r in rhos:
                        for where in ("centre", "edge"):
                            for j in range(6):
                                k_ = place_key.get((where, r, j, None if where == "centre" else (kind, a)))
                                if k_ is None:
                                    continue
                                Q = places[k_]
                                ri = np.linalg.norm(Q[None] - X, axis=1)
                                base = np.floor((ri.min() * W - (hs + 0.5) * W) / delta) * delta
                                wts = 1.0 / (len(X) * ri)
                                add_row(t_lo + base, spread(bw0, ri * W - base, wts), (kind, a, "A", r, where, rel[j], k_))
                                add_row(t_lo + base, spread(bw0, ri * W + X[:, 0] * W - base, wts), (kind, a, "B", r, where, rel[j], k_))
                                add_row(t_lo + base, spread(bo, ri * W - base, wts), (kind, a, "C", r, where, rel[j], k_))
                                if star:                              # (A) and (B) on a lattice fine enough that a step is under 0.5 time units (64 at most)
                                    nf = int(min(64, max(16, np.ceil(2 * a * W))))
                                    if (kind, a, nf) not in fine_pts:
                                        fine_pts[(kind, a, nf)] = points(kind, a, nf)
                                    Xf = fine_pts[(kind, a, nf)]
                                    rf = np.linalg.norm(Q[None] - Xf, axis=1)
                                    wf = 1.0 / (len(Xf) * rf)
                                    add_row(t_lo + base, spread(bw0, rf * W - base, wf), (kind, a, "A*", r, where, rel[j], k_))
                                    add_row(t_lo + base, spread(bw0, rf * W + Xf[:, 0] * W - base, wf), (kind, a, "B*", r, where, rel[j], k_))
                                    if where == "centre" and r == rhos[0] and j == 0 and it == 0:
                                        Xh = points(kind, a, nf // 2)
                                        rh = np.linalg.norm(Q[None] - Xh, axis=1)
                                        star_conv[(kind, a)] = (nf, spread(bw0, rh * W - base, 1.0 / (len(Xh) * rh)).max() / (bw0.max() / r), spread(bw0, rf * W - base, wf).max() / (bw0.max() / r))
                                if where == "centre" and r == rhos[0] and j == 0 and it == 0:
                                    # convergence in the lattice ((A) and (C)), and the shell theorem: the ball's burst against the far form factor
                                    for ns in (3, 5, 8, 16):
                                        Xc = points(kind, a, ns)
                                        rc = np.linalg.norm(Q[None] - Xc, axis=1)
                                        bc = np.floor((rc.min() * W - (hs + 0.5) * W) / delta) * delta
                                        convergence[(W, kind, a, ns, "A")] = spread(bw0, rc * W - bc, 1.0 / (len(Xc) * rc)).max() / (bw0.max() / r)
                                        if (kind, a, ns) in own:
                                            Xo, bo_ = own[(kind, a, ns)]
                                            ro = np.linalg.norm(Q[None] - Xo, axis=1)
                                            convergence[(W, kind, a, ns, "C")] = spread(bo_, ro * W - bc, 1.0 / (len(Xo) * ro)).max() / (bw0.max() / r)
                                    if kind == "ball":
                                        Xc = points(kind, a, 16)
                                        rc = np.linalg.norm(Q[None] - Xc, axis=1)
                                        bc = np.floor((rc.min() * W - (hs + 0.5) * W) / delta) * delta
                                        near = spread(bw0, rc * W - bc, 1.0 / (len(Xc) * rc))
                                        farv = spread(bw0, (r - Xc[:, 0]) * W - bc, np.full(len(Xc), 1.0 / (len(Xc) * r)))
                                        Ln = min(len(near), len(farv))
                                        near, farv = near[:Ln], farv[:Ln]
                                        Lp = len(near) + len(bw0)
                                        om = 2 * np.pi * np.fft.rfftfreq(Lp, delta)
                                        ana = np.fft.irfft(np.fft.rfft(bw0, Lp) * form_factor("ball", a, om, W, "+x") * np.exp(-1j * om * (r * W - bc)), Lp)[:len(near)] / r
                                        checks.append((a, near.max(), farv.max(), ana.max(), np.abs(near - ana).max() / ana.max(), np.abs(farv - ana).max() / ana.max()))
                Bt = np.ascontiguousarray(np.array(rows).T)            # (half steps, rows)
                del rows
                tops_u = Bt.max(axis=0)
                gq, grow, gplace = [], [], []
                for ir, info in enumerate(rowinfo):
                    sel = qgrid[(qgrid * tops_u[ir] >= window[0]) & (qgrid * tops_u[ir] <= window[1])]
                    gq += list(sel); grow += [ir] * len(sel); gplace += [info[-1]] * len(sel)
                for k_ in range(len(places)):                         # the write alone
                    gq.append(0.0); grow.append(0); gplace.append(k_)
                gq, grow, gplace = np.array(gq), np.array(grow), np.array(gplace)
                efn = lambda j: Ent[j][gplace] + gq * Bt[j][grow]
                print(f"  target {it + 1}: {len(Pall)} grains of clumps followed in the write ({time.time() - t_start:.0f} s); {len(rowinfo)} bursts, {len(gq)} neighbours to follow", flush=True)
                m_n, _, _, _ = follow(efn, np.tile(up0, (len(gq), 1)), n_n)
                turned = m_n[:, 2] < 0
                alone = {k_: bool(turned[(gq == 0) & (gplace == k_)][0]) for k_ in range(len(places))}
                for ir, info in enumerate(rowinfo):
                    kind, a, variant, r, where, rl, k_ = info
                    key = (kind, a, variant, r, where, rl if variant in ("B", "B*") else "")
                    A_ = agg.setdefault(key, dict(n=0, tops=[], hits=np.zeros(len(qgrid)), alone=0, low=0, lastw=[], sets={}))
                    sel = grow == ir
                    sel[-len(places):] = False
                    qi = np.searchsorted(qgrid, gq[sel] * (1 - 1e-9))
                    hit = np.zeros(len(qgrid))
                    if sel.any():
                        hit[qi] = turned[sel]
                        hit[qi.max() + 1:] = 1.0                      # above the window counted as turned (it matters for the half point only)
                        A_["low"] += int(turned[sel][0])
                    A_["hits"] += hit
                    A_["sets"][it // n_targets] = A_["sets"].get(it // n_targets, 0) + hit
                    A_["n"] += 1
                    A_["tops"].append(tops_u[ir])
                    A_["alone"] += int(alone[k_])
                    bu = Bt[:, ir]
                    A_["lastw"].append(0.5 * dt * float((bu > 0.5 * bu.max()).sum()))
                del Bt, Ent
                print(f"    followed ({time.time() - t_start:.0f} s)", flush=True)
            print(f"  the point source: s'' tops at {np.mean(point_tops):.3f} ({min(point_tops):.3f} to {max(point_tops):.3f}); {len(targets)} targets")
            print("  check of the shell theorem and the form factor (ball, (A), the neighbour 2 widths ahead, lattice n = 16): top of the burst per unit q (times 4 pi / W^2): the sum over the points, the far parabola, the form factor; largest differences over the top (sum, parabola)")
            for a, nr, fv, an, e1, e2 in checks:
                print(f"    a = {a:4.2f}: {nr:.5f}, {fv:.5f}, {an:.5f};  {e1:.4f}, {e2:.4f}")
            print("  convergence in the lattice (the burst's top at 2 widths ahead as a share of the point's, first target): n = 3, 5, 8, 16 for (A); n = 3, 5, 8 for (C)")
            for kind, a in combos:
                print(f"    {kind} a = {a:4.2f}: (A) " + ", ".join(f"{convergence.get((W, kind, a, ns, 'A'), np.nan):.4f}" for ns in (3, 5, 8, 16))
                      + ";  (C) " + ", ".join(f"{convergence.get((W, kind, a, ns, 'C'), np.nan):.4f}" for ns in (3, 5, 8)))
            if star_conv:
                print("  the fine lattice (A*): n, and the burst's top at 2 widths ahead as a share of the point's with n / 2 and with n: " + "; ".join(f"{k[0]} {k[1]:g}: n = {v[0]}, {v[1]:.4f}, {v[2]:.4f}" for k, v in star_conv.items()))
            print("  (C): grains of the clump turned by the write (all targets): " + "; ".join(f"{k[0]} {k[1]:g} n={k[2]}: {v[0]} of {v[1]}" for k, v in turned_own.items()))
            print("  shape, a, way, rho, where, side | burst's top per unit q at the neighbour (mean), share of the point's | lasts (half height) | turned by the write alone | first turned at q (top there) | half at q | rows whose lowest q turned")
            ref = {r: np.mean(agg[("point", 0.0, "point", r, "centre", "")]["tops"]) for r in rhos}
            res_w = {}
            for key in sorted(agg, key=lambda k: (k[0] != "point", k[0], k[1], k[2], k[3], k[4], k[5])):
                A_ = agg[key]
                frac = A_["hits"] / A_["n"]
                i1 = np.flatnonzero(frac > 0)
                ih = np.flatnonzero(frac >= 0.5)
                tm = float(np.mean(A_["tops"]))
                q1 = qgrid[i1[0]] if len(i1) else np.nan
                qh = qgrid[ih[0]] if len(ih) else np.nan
                if A_["alone"]:                                       # the write alone turns some: no burst needed
                    q1 = 0.0
                per_set = [qgrid[np.flatnonzero(v > 0)[0]] if (v > 0).any() else np.nan for _, v in sorted(A_["sets"].items())]
                kind, a, variant, r, where, rl = key
                res_w[key] = dict(top=tm, share=tm / ref[r], q1=q1, qh=qh, alone=A_["alone"], n=A_["n"], low=A_["low"], per_set=per_set)
                print(f"    {kind:5s} {a:4.2f} {variant:5s} {r:g} {where:6s} {rl:6s} | {tm:9.4f}  {tm / ref[r]:6.3f} | {np.mean(A_['lastw']):5.1f} | {A_['alone']:2d} of {A_['n']:2d} | {q1:8.3f} ({q1 * tm:.2f}) [sets: "
                      + ", ".join(f"{v:.3g}" for v in per_set) + f"] | {qh:8.3f} | {A_['low']}", flush=True)
            results[(W, "neighbours")] = res_w
        # ---------------- (ii) the read's answer at the listeners ----------------
        if reading:
            targets = []
            for seed in seeds:
                rng = np.random.default_rng(seed)
                T_all = 0.25 + 0.5 * rng.random((40, 3))
                targets += [T_all[k] for k in range(n_read)]
            off = np.arange((-3 - amax) * W, (4 + amax) * W + 1e-9, delta)   # the window round the read's moment
            rec_from = tau0 + off[0] - (amax + 0.5) * W - 5.0
            n_r = int((tau0 + off[-1] + (amax + 0.5) * W + 5.0) / dt) + 1
            red, tops_point, gather_check = {}, [], []
            for it, T in enumerate(targets):
                Xs = [points(kind, a, ns) for kind, a, ns in sets]
                Pall = np.concatenate([T[None]] + [T[None] + w * X for X in Xs])
                Er = strength * field(Pall, T)
                m_u, s_u, r_u, t_rec0 = follow(on_tt1(Er, scale), np.tile(up0, (len(Pall), 1)), n_r, rec_=rec, rec_from=rec_from)
                m_d, s_d, r_d, _ = follow(on_tt1(Er, scale), np.tile(up0 * [1, 1, -1], (len(Pall), 1)), n_r, rec_=rec, rec_from=rec_from)
                s_u -= r_u[:, None].astype(np.float32)
                s_d -= r_d[:, None].astype(np.float32)
                flips = int((m_u[:, 2] < 0).sum() + (m_d[:, 2] > 0).sum())
                tg = t_rec0 + delta * np.arange(s_u.shape[1])
                dC = np.linalg.norm(S - T[None], axis=1)
                normC = np.sum(1 / dC)
                tq_ = tau0 + off
                def heard(X, sig, sweep=False):                        # the array aimed at the centre, every point with the same sig
                    dX = np.linalg.norm((T[None] + w * X)[:, None, :] - S[None], axis=2)   # (points, listeners)
                    sh = (dX - dC[None]) * scale + (X[:, :1] * W if sweep else 0.0)      # how much later point i is heard at listener j than the centre
                    wt = (1.0 / dX) / (len(X) * normC)
                    base = np.floor(sh.min() / delta) * delta - delta
                    out = spread(sig.astype(float), sh.ravel() - base, wt.ravel())
                    return np.interp(tq_ - base, tg[0] + delta * np.arange(len(out)), out)
                def heard_own(X, rows_):                               # the same, every point with its own record
                    dX_all = np.linalg.norm((T[None] + w * X)[:, None, :] - S[None], axis=2)
                    res = np.zeros(len(tq_))
                    for c0 in range(0, len(X), 8):
                        dX = dX_all[c0:c0 + 8]
                        sh = (dX - dC[None]) * scale
                        wt = (1.0 / dX) / (len(X) * normC)
                        fi = ((tq_[None, None, :] - sh[:, :, None]) - tg[0]) / delta
                        i0 = np.clip(np.floor(fi).astype(int), 0, len(tg) - 2)
                        f = fi - i0
                        ci = (c0 + np.arange(len(dX)))[:, None, None]
                        v = (1 - f) * rows_[ci, i0] + f * rows_[ci, i0 + 1]
                        res += np.einsum("ij,ijk->k", wt, v)
                    return res
                def single(X, sig, u):                                 # one far listener in the direction u, aimed at the centre
                    sh = -(X @ u) * W
                    base = np.floor(sh.min() / delta) * delta - delta
                    out = spread(sig.astype(float), sh - base, np.full(len(X), 1.0 / len(X)))
                    return np.interp(tq_ - base, tg[0] + delta * np.arange(len(out)), out)
                def measures(dlt):
                    s1_ = np.diff(dlt) / delta
                    s0_ = (dlt[2:] - 2 * dlt[1:-1] + dlt[:-2]) / delta ** 2
                    th = int(round(0.5 / delta))                         # H160's sampling: every half time unit
                    c_ = dlt[::th]
                    hs1 = np.diff(c_) / 0.5
                    hs0 = (c_[2:] - 2 * c_[1:-1] + c_[:-2]) / 0.25
                    return dict(top=(np.abs(s0_).max(), np.abs(s1_).max(), np.abs(dlt).max()),
                                size=(np.sqrt(np.sum(s0_ ** 2) * delta), np.sqrt(np.sum(s1_ ** 2) * delta), np.sqrt(np.sum(dlt ** 2) * delta)),
                                top_half=(np.abs(hs0).max(), np.abs(hs1).max(), np.abs(c_).max()))
                pt = np.interp(tq_, tg, s_u[0] - s_d[0])
                mp = measures(pt)
                tops_point.append(mp["top_half"])
                c0 = 1
                for (kind, a, ns), X in zip(sets, Xs):
                    sl = slice(c0, c0 + len(X)); c0 += len(X)
                    for variant in ("A", "B", "C"):
                        if variant == "A":
                            hd = heard(X, s_u[0]) - heard(X, s_d[0])
                        elif variant == "B":
                            hd = heard(X, s_u[0], sweep=True) - heard(X, s_d[0], sweep=True)
                        else:
                            hd = heard_own(X, s_u[sl]) - heard_own(X, s_d[sl])
                        mc = measures(hd)
                        R = red.setdefault((kind, a, ns, variant), dict(top=[], size=[]))
                        R["top"].append([mc["top"][i] / mp["top"][i] for i in range(3)])
                        R["size"].append([mc["size"][i] / mp["size"][i] for i in range(3)])
                    if it == 0 and ns == 3 and a == radii[len(radii) // 2]:   # the two ways of summing, tried on the same records
                        rep = np.repeat(s_u[:1], len(X), axis=0)
                        gather_check.append((kind, a, np.abs(heard_own(X, rep) - heard(X, s_u[0])).max() / np.abs(heard(X, s_u[0])).max()))
                    if ns == ns_use:
                        for lab, u in (("+x", np.array([1.0, 0, 0])), ("diagonal", np.ones(3) / np.sqrt(3))):
                            hd = single(X, s_u[0], u) - single(X, s_d[0], u)
                            Xf = points(kind, a, 16)
                            hf = single(Xf, s_u[0], u) - single(Xf, s_d[0], u)
                            whole = (s_u[0] - s_d[0]).astype(float)      # the form factor applied to the point answer's spectrum (the whole record)
                            Lp = 2 * len(whole)
                            om = 2 * np.pi * np.fft.rfftfreq(Lp, delta)
                            ana = np.interp(tq_, tg, np.fft.irfft(np.fft.rfft(whole - whole[0], Lp) * form_factor(kind, a, om, W, lab), Lp)[:len(whole)] + whole[0])
                            ma, mf, mn = measures(ana), measures(hf), measures(hd)
                            Rs = red.setdefault((kind, a, "single " + lab), dict(top=[], fine=[], ana=[], err=[]))
                            Rs["top"].append([mn["top"][i] / mp["top"][i] for i in range(3)])
                            Rs["fine"].append([mf["top"][i] / mp["top"][i] for i in range(3)])
                            Rs["ana"].append([ma["top"][i] / mp["top"][i] for i in range(3)])
                            dd = lambda v: v[2:] - 2 * v[1:-1] + v[:-2]
                            Rs["err"].append((np.abs(hf - ana).max() / np.abs(ana).max(), np.abs(dd(hf) - dd(ana)).max() / np.abs(dd(ana)).max()))
                print(f"  read, target {it + 1}: {len(Pall)} grains followed up and down; grains turned by the read: {flips} ({time.time() - t_start:.0f} s)", flush=True)
            tp = np.mean(tops_point, axis=0)
            print(f"  the point grain's up-less-down answer, top with a sample every half time unit (H160: 0.00282, 0.00884, 0.0587 for the width 10): as it comes {tp[0]:.5f}, summed once {tp[1]:.5f}, summed twice {tp[2]:.4f}")
            print("  check, every point with the centre's record summed point by point against the shared sum: largest difference over the top " + "; ".join(f"{k} {a:g}: {e:.1e}" for k, a, e in gather_check))
            print("  the read's answer at the 98 listeners, share of the point grain's left (mean of the targets): top as it comes, summed once, summed twice | size (root of the sum of squares) the same three")
            for kind, a in combos:
                for ns in per_radius:
                    for variant in ("A", "B", "C"):
                        R = red.get((kind, a, ns, variant))
                        if R is None:
                            continue
                        t_, z_ = np.mean(R["top"], axis=0), np.mean(R["size"], axis=0)
                        print(f"    {kind:5s} a = {a:4.2f} n = {ns} {variant}: {t_[0]:.3f} {t_[1]:.3f} {t_[2]:.3f} | {z_[0]:.3f} {z_[1]:.3f} {z_[2]:.3f}")
            print(f"  one far listener, (A): top as it comes, summed once, summed twice: the lattice n = {ns_use} | n = 16 | the form factor applied to the point answer; largest difference n = 16 against the form factor, over its top")
            for kind, a in combos:
                for lab in ("+x", "diagonal"):
                    Rs = red.get((kind, a, "single " + lab))
                    if Rs is None:
                        continue
                    t_, f_, a_ = np.mean(Rs["top"], axis=0), np.mean(Rs["fine"], axis=0), np.mean(Rs["ana"], axis=0)
                    er = np.max(Rs["err"], axis=0)
                    print(f"    {kind:5s} a = {a:4.2f} {lab:8s}: {t_[0]:.3f} {t_[1]:.3f} {t_[2]:.3f} | {f_[0]:.3f} {f_[1]:.3f} {f_[2]:.3f} | {a_[0]:.3f} {a_[1]:.3f} {a_[2]:.3f};  summed twice {er[0]:.4f}, as it comes {er[1]:.4f}")
            print("  (C), the share of the answer's size summed once left, target by target: " + "; ".join(f"{kind} {a:g}: " + ", ".join(f"{v[1]:.3f}" for v in red[(kind, a, ns_use, 'C')]['size']) for kind, a in combos))
            results[(W, "reading")] = {k: {kk: np.mean(v[kk], axis=0) for kk in ("top", "size")} for k, v in red.items() if "size" in v}
        # ---------------- H161 redone with the reduction ----------------
        if reading and neighbours and W == 10.0:
            import scipy.constants as C
            gam = C.physical_constants["electron gyromag. ratio"][0]
            rd, nb = results[(W, "reading")], results[(W, "neighbours")]
            print("  H161 redone (1 % misread, strength 0.2, 98 listeners, 300 K; noise flat in the sound summed once): q needed = H161's q over the share of the answer left, (C), "
                  "by its size summed once (by its top summed once in brackets); the solid clump's radius from q; and the q at which such a clump's burst first turns a grain at rho from its centre, (C) (near edge of a neighbouring clump in brackets)")
            av = np.array([0.0] + list(radii))
            for kind in shapes:
                Rv = np.array([1.0] + [rd[(kind, a, ns_use, "C")]["size"][1] for a in radii])
                Rt = np.array([1.0] + [rd[(kind, a, ns_use, "C")]["top"][1] for a in radii])
                for name, lam, Ms, rho_m, c in (("Terfenol-D", 1000e-6, 1.0, 9250.0, 1800.0), ("Galfenol", 250e-6, 1.7, 7800.0, 2800.0)):
                    for Bk in (0.1, 0.03, 0.01):
                        K = Bk * Ms / (2 * C.mu_0)
                        Cm = rho_m * c * c
                        kappa = (1.5 * lam) ** 2 * Cm / K
                        tu = 1 / (gam * Bk)
                        hold = K / (1.5 * lam) / Cm
                        sig_p = np.sqrt(C.k * 300.0 / (2 * np.pi * Cm * c ** 3 * 0.5 * tu))
                        q0 = sig_p / (W * W / (4 * np.pi * 64.0) * hold * 0.00884 * tu) / 6.34
                        grid_a = np.linspace(1e-3, amax, 6000)
                        sol = {}
                        for lab, Rarr in (("size", Rv), ("top", Rt)):
                            ok = np.flatnonzero(kappa * (4 * np.pi / 3) * grid_a ** 3 * np.interp(grid_a, av, Rarr) >= q0)
                            sol[lab] = (grid_a[ok[0]], q0 / np.interp(grid_a[ok[0]], av, Rarr)) if len(ok) else (np.nan, np.nan)
                        a_pt = (3 * q0 / (4 * np.pi * kappa)) ** (1 / 3)
                        a_s = sol["size"][0]
                        spare = []
                        for r in rhos:
                            qc = np.array([nb[(kind, a, "C", r, "centre", "")]["q1"] for a in radii])
                            qe = np.array([nb.get((kind, a, "C", r, "edge", ""), {"q1": np.nan})["q1"] for a in radii])
                            f_ = lambda v: float(np.exp(np.interp(a_s, np.array(radii), np.log(v)))) if np.isfinite(a_s) else np.nan
                            ok_e = np.isfinite(qe)
                            e_ = float(np.exp(np.interp(a_s, np.array(radii)[ok_e], np.log(np.maximum(qe[ok_e], 1e-30))))) if ok_e.any() and np.isfinite(a_s) and a_s <= np.array(radii)[ok_e].max() else np.nan
                            spare.append(f"{r:g}: {f_(qc):.2f} ({e_:.2f})")
                        print(f"    {kind:5s} {name:10s} {Bk:4.2f} T: kappa {kappa:6.3f}; H161's q {q0:.3f} (point; a solid ball of radius {a_pt:.3f}); with the reduction: q {sol['size'][1]:.3f} ({sol['top'][1]:.3f}), "
                              f"radius {sol['size'][0]:.3f} ({sol['top'][0]:.3f}); the burst first turns a neighbour at q, rho = " + ", ".join(spare), flush=True)
    print(f"done in {time.time() - t_start:.0f} s")
    return results


def clump_turning_times(seeds=(168, 17), a=1.0, ns=5, W=10.0, dt=0.05):
    """H168, a probe after the first small run: in (C) the burst of a ball 1 width in radius at a
    neighbour 2 widths away was 1.38 times that of (A) (all together), not smaller. Guess, written
    before this probe: the focused write reaches a point x of the clump at a time shifted by
    -<u>.x, <u> the mean of the unit vectors from the target to the senders (weighted as the sum
    weights them), since the target is off the block's centre; that is a sweep, which keeps the
    clump in step toward some neighbours. Check: the moment of each grain's largest s'' against
    x, fitted by a plane; its slope against -<u> W; and the spread of the moments about the plane."""
    g_ = np.linspace(0, 1, 5)
    S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
    N, w, full = len(S), 0.01, 0.4 / 0.6
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    sn, cs = np.sin(np.pi / 4), np.cos(np.pi / 4)
    tt1 = np.arange(-10 * w, 16 * w, w / 10)
    scale = W / w
    g = (np.arange(-ns, ns) + 0.5) * a / ns
    X = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3)
    X = X[np.linalg.norm(X, axis=1) <= a]
    for seed in seeds:
        rng = np.random.default_rng(seed)
        T = (0.25 + 0.5 * rng.random((40, 3)))[0]
        dT = np.linalg.norm(T[None] - S, axis=1)
        P = T[None] + w * np.concatenate([np.zeros((1, 3)), X])
        dP = np.linalg.norm(P[:, None, :] - S[None], axis=2)
        E = full * np.sum((dT[None] / dP)[:, :, None] * shape((tt1[None, None, :] + dT[None, :, None] - dP[:, :, None]) / w), axis=1) / N
        u = (S - T[None]) / dT[:, None]
        n = int((60 + 10 * W + 2 * W + 60) / dt)
        m = np.tile(np.array([1e-3, 0.0, 1.0]) / np.sqrt(1 + 1e-6), (len(P), 1))
        rec = []
        for k in range(n):
            tau = k * dt
            def ef(t):
                x = (t - 60.0) / scale + tt1[0]
                i = (x - tt1[0]) / (tt1[1] - tt1[0])
                if i < 0 or i >= len(tt1) - 1:
                    return np.zeros(len(P))
                i0 = int(i); f = i - i0
                return (1 - f) * E[:, i0] + f * E[:, i0 + 1]
            def rhs(m_, e, t):
                r = 0.3 * min(t / 50.0, 1.0)
                h = np.stack([r * sn + 0 * e, 0 * e, -r * cs + (1 - e) * m_[:, 2]], axis=1)
                mxh = np.cross(m_, h)
                return -(mxh + 0.1 * np.cross(m_, mxh)) / 1.01
            rec.append(m[:, 2] ** 2)
            e0, e1, e2 = ef(tau), ef(tau + dt / 2), ef(tau + dt)
            k1 = rhs(m, e0, tau); k2 = rhs(m + dt / 2 * k1, e1, tau + dt / 2); k3 = rhs(m + dt / 2 * k2, e1, tau + dt / 2); k4 = rhs(m + dt * k3, e2, tau + dt)
            m = m + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            m /= np.linalg.norm(m, axis=1)[:, None]
        s = np.array(rec).T
        b = (s[:, 2:] - 2 * s[:, 1:-1] + s[:, :-2]) / dt ** 2
        tmax = dt * (1 + np.argmax(b, axis=1))
        tops = b.max(axis=1)
        A = np.concatenate([np.ones((len(P), 1)), np.concatenate([np.zeros((1, 3)), X])], axis=1)
        coef, *_ = np.linalg.lstsq(A, tmax, rcond=None)
        resid = tmax - A @ coef
        # where the field itself tops, and its own plane
        ftop = tt1[np.argmax(E, axis=1)] * scale
        cf, *_ = np.linalg.lstsq(A, ftop, rcond=None)
        wsum = (dT[None] / dP[:1]).ravel()
        ubar = (wsum[:, None] * u).sum(axis=0) / wsum.sum()
        r_ = np.linalg.norm(X, axis=1)
        print(f"set {seed}: target {np.round(T, 3)}; ball a = {a}, {len(X)} grains, width {W:g}")
        print(f"    moment of the largest s'': plane slope (time units a width) {np.round(coef[1:], 2)}, scatter about the plane {resid.std():.2f}; the field's top: slope {np.round(cf[1:], 2)}")
        print(f"    -<u> W = {np.round(-ubar * W, 2)} (|<u>| = {np.linalg.norm(ubar):.3f})")
        for lo, hi in ((0, 0.25), (0.25, 0.5), (0.5, 0.75), (0.75, 1.01)):
            sel = (r_ >= lo * a) & (r_ < hi * a)
            print(f"    grains at {lo * a:.2f} to {hi * a:.2f} widths: top of s'' {tops[1:][sel].mean():.3f} (centre {tops[0]:.3f}), moment after the centre's {np.mean(tmax[1:][sel] - tmax[0]):+.2f} (scatter {np.std(tmax[1:][sel]):.2f})")


def long_pull_in_the_lasting_stream(seeds=(131, 9), places=5000, spacings=(6.0, 4.0, 3.0), writes=160, balls=(1.0, 5.0, 25.0), fine=1, workers=2, check=2, shuffle=0):
    """H169: the push with a long weak pull in the lasting stream (the item H124 left open: "a
    stream with strong-push, weak-pull pulses was not run"). H124: a sender that comes to rest
    pushes and pulls with equal areas; a ball of radius a pulse lengths, pushed out and left out,
    sends far away the push u(x) (a bell, x in pulse lengths) less a pull that is the push spread
    over the time a: s_a(x) = u(x) - (1/a) * integral of u(y) exp(-(x - y)/a) over y < x (from
    g' + g/a = a u'). Its largest pull against its largest push is 0.80, 0.34 and 0.09 for a = 1, 5
    and 25. H131's lasting stream (98 senders on the faces of the block, 160 writes, targets in the
    middle half, 5000 other places, threshold 0.4 = 0.6 of the sum) is run with each sender's
    pulse replaced by s_a for a = 1, 5, 25, against the present two-signed pulse (the slope of a
    bell, H113 to H131) and the one-signed push u itself (no physical sender gives it; a bound).
    Each pulse is scaled to a largest push of 1, and the senders time it so that the tops meet at
    the target. The field is the bells laid onto the time grid, as in H131, and the pull is added
    by running the bells' field through the exponential memory of time a (exact for a field that
    is straight between grid points; checked against the plain sum of s_a at a few places). The
    balls themselves are not in the block: only their far pulse is used (a ball of 25 pulse
    lengths has a radius of a quarter of the block's side, half the block across, and would
    overlap its neighbours; s_a is the pressure of a lone ball everywhere outside it; wording
    corrected after the run).
    Predictions, written before the first run (by hand; the mean push at a place is the senders'
    rate of pulses times a pulse's area, full * <amp> * sqrt(2 pi) / spacing, <amp> the mean of
    (distance sender-target)/(distance sender-place), taken as 1.05 to 1.15):
    (1) The two-signed pulse gives back H131: worst of 5000 places 0.273, 0.298 (every 6) and
        0.395, 0.355 (every 3), weakest target 0.542, 0.568, 0.500, 0.293, each within 0.002.
    (2) The one-signed push piles up: its mean field in the middle of the stream is 0.27 to 0.34
        (every 6), 0.40 to 0.50 (every 4), 0.54 to 0.66 (every 3); over half of the 5000 places
        pass 0.4 at every 6, and all of them at every 4 and 3; no target is lost. It is first
        clean (no place past 0.4) at a write every 12 pulse lengths (of 9, 12, 18: places past 0.4
        at 9, none at 12 and 18).
    (3) The long pull does not pile up without end: the pulls of all earlier pulses add to a
        steady pull equal to the mean push, reached in about a pulse lengths, so in the middle of
        the stream the mean field is within 0.01 of zero for a = 1, 5, 25, at every spacing, with
        160 writes and with 320; with 320 writes the worst place is within 0.03 of that with 160.
    (4) But the pull lags the push by a: at the start of the stream (the senders' pulses reach a
        place over some 60 to 120 pulse lengths) the mean is positive and at the end negative, by
        about a / (that time) of the one-signed mean. For a = 25: the first eighth of the stream
        has a mean of 0.04 to 0.12 at every 6 and 0.08 to 0.20 at every 3, the last eighth as much
        below zero; for a = 1 under 0.02 either way.
    (5) a = 1 and a = 5 behave like the two-signed pulse: worst place within 0.05 of it at each
        spacing and set, no place past 0.4 and no target lost at every 6 and every 4.
    (6) a = 25: at every 6 no place past 0.4 (worst 0.28 to 0.38) and no target lost; at every 3
        places past 0.4 (1 to 100 of 5000 in a set), most of the 50 highest places with their top
        in the first quarter of the stream, and 1 to 5 of the 320 targets lost, mostly among the
        last 20 writes (the pull outlasting the stream's end). Every 4 is clean.
    So the writes must be as far apart as for the two-signed pulse (every 4) for a = 1 and 5,
    every 4 to 6 for a = 25 (set by the stream's start and end, not by a growing pile), and every
    12 for the push without a pull.
    After the first runs (not predictions): a column was added with the worst place counted only in
    the middle half of the stream's time, and the swing of the field about each place's mean
    there; and shuffle=1, a test of why the ball of 25 swings more than its energy says: the other
    places' pulses are put at random times over the same span, so that pulses of one write no
    longer reach a place in clumps."""
    import multiprocessing as mp
    from scipy.signal import lfilter
    from scipy.special import erfc, erfcx
    g_ = np.linspace(0, 1, 5)
    S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
    N, w, full, nw = len(S), 0.01, 0.4 / 0.6, writes
    dtg = w / (5 * fine)
    K = int(10.4 * 5 * fine) + 2                                     # a bell is laid on K grid points, from 5 widths before its top to 5.4 after
    k_ = np.arange(K)
    names = ["two-signed (present)", "push only (ideal)"] + [f"ball of {a:g}" for a in balls]
    def s_exact(x, a):                                               # H124's far pulse of a ball of radius a, out and stay, before scaling
        z = (1 / a - x) / np.sqrt(2)
        pos = z > 0
        t = np.empty_like(x)
        t[pos] = erfcx(z[pos]) * np.exp(-x[pos] ** 2 / 2)
        t[~pos] = np.exp(1 / (2 * a * a) - x[~pos] / a) * erfc(z[~pos])
        return np.exp(-x * x / 2) - np.sqrt(np.pi / 2) / a * t
    def pull(f, a):                                                  # f less (1/tau) * its exponential memory of time tau = a w
        tau = a * w
        lam = np.exp(-dtg / tau)
        A_ = tau * (1 - lam)
        B_ = tau - tau * tau * (1 - lam) / dtg
        return f - lfilter([B_, A_ - B_], [1.0, -lam], f, axis=-1) / tau
    # the single pulses on the grid: top, where it lies, pull against push, areas, against H124's formula
    peak, xp = {}, {}
    print("the pulses (one sender, on the time grid; x in pulse lengths)")
    print("   pulse                   largest push   its place (x)   largest pull / largest push   time sum / time sum of its size   energy / top^2   grid against H124's formula (largest difference / top)")
    for a in balls:
        x = np.arange(-12.0, 12 * a + 40.0, 1 / (5 * fine))
        r_ = pull(np.exp(-x * x / 2), a)
        se = s_exact(x, a)
        peak[a], xp[a] = r_.max(), x[np.argmax(r_)]
        print(f"   ball of {a:4g}            {r_.max():.4f}         {x[np.argmax(r_)]:+.2f}            {-r_.min() / r_.max():.3f}                         {r_.sum() / np.abs(r_).sum():+.5f}                          {np.sum(r_ ** 2) / (5 * fine) / r_.max() ** 2:.3f}           {np.max(np.abs(r_ - se)) / r_.max():.1e}")
    x = np.arange(-12.0, 12.0, 1 / (5 * fine))
    print(f"   two-signed              1.0000         +0.00            1.000                         +0.00000                          {np.sum(((x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)) ** 2) / (5 * fine):.3f}")
    print(f"   push only               1.0000         +0.00            0.000                         +1.00000                          {np.sum(np.exp(-x * x)) / (5 * fine):.3f}", flush=True)
    offs = [0.0, -1.0] + [-1.0 + xp[a] for a in balls]               # where each pulse's top lies against the moment it was timed for (widths)
    nsh = len(names)
    for spacing in spacings:
        for seed in seeds:
            rng = np.random.default_rng(seed)
            T = 0.25 + 0.5 * rng.random((nw, 3))
            pts = 0.25 + 0.5 * rng.random((int(places * 1.5) + 50, 3))
            pts = pts[np.min(np.linalg.norm(pts[:, None, :] - T[None], axis=2), axis=1) > 5 * w][:places]
            P = np.concatenate([T, pts])
            dT = np.linalg.norm(T[:, None, :] - S[None], axis=2)
            base, dTf = (2.0 + spacing * w * np.arange(nw)[:, None] - dT).reshape(-1), dT.reshape(-1)
            t0 = base.min() - 1.0
            n_t = int((base.max() + 2.0 - t0) / dtg) + K + 10
            moment = 2.0 + spacing * w * np.arange(nw)                 # target k's moment
            def one_place(p):
                dp = np.tile(np.linalg.norm(P[p][None] - S, axis=1), nw)
                arr, amp = base + dp, dTf / dp
                if shuffle and p >= nw:                                # a test, after the first runs: the same pulses at random times over the same span
                    arr = np.random.default_rng(seed * 100003 + p).uniform(arr.min(), arr.max(), len(arr))
                i0 = np.floor((arr - 6 * w - t0) / dtg).astype(int)
                idx = i0[:, None] + k_[None]
                y = (t0 + idx * dtg - arr[:, None]) / w + 1           # the bell's top at y = 0, one width before the moment
                G = np.exp(-y * y / 2)
                fG = np.bincount(idx.ravel(), weights=(amp[:, None] * G).ravel(), minlength=n_t)
                fD = np.bincount(idx.ravel(), weights=(amp[:, None] * y * G).ravel(), minlength=n_t) * np.exp(0.5)
                assert len(fG) == n_t
                F = [fD, fG] + [pull(fG, a) / peak[a] for a in balls]
                return F, arr, amp
            def chunk(ps, q):
                top = np.zeros((nsh, len(ps))); mid = np.zeros((nsh, len(ps))); frac = np.zeros((nsh, len(ps))); own = np.full((nsh, len(ps)), np.nan)
                win = np.zeros((nsh, 8)); nwin = 0; acc = np.zeros(nsh); cnt = 0; diff = np.zeros(nsh); vm = np.zeros(nsh)
                for c, p in enumerate(ps):
                    F, arr, amp = one_place(p)
                    lo, hi = int((arr.min() - t0) / dtg), int((arr.max() - t0) / dtg)
                    edges = np.linspace(lo, hi, 9).astype(int)
                    for s_, f in enumerate(F):
                        top[s_, c] = f.max()
                        mid[s_, c] = f[edges[2]:edges[6]].max()
                        frac[s_, c] = (np.argmax(f) - lo) / (hi - lo)
                        if p < nw:
                            ic = int(round((moment[p] + offs[s_] * w - t0) / dtg))
                            own[s_, c] = f[ic - 5 * fine: ic + 5 * fine + 1].max()
                        elif p < nw + 300:
                            win[s_] += [f[edges[i]:edges[i + 1]].mean() for i in range(8)]
                            acc[s_] += np.sum(f[lo:hi] ** 2)
                            vm[s_] += np.var(f[edges[2]:edges[6]])
                    if nw <= p < nw + 300:
                        nwin += 1; cnt += hi - lo
                    if nw <= p < nw + check:                           # the laid-on field against the plain sum, at the 100 highest times of each pulse
                        for s_, f in enumerate(F):
                            j = np.argsort(f)[-100:]
                            xx = (t0 + j[:, None] * dtg - arr[None]) / w + 1
                            if s_ == 0:
                                v = xx * np.exp(-xx * xx / 2) * np.exp(0.5)
                            elif s_ == 1:
                                v = np.exp(-xx * xx / 2)
                            else:
                                v = s_exact(xx.ravel(), balls[s_ - 2]).reshape(xx.shape) / peak[balls[s_ - 2]]
                            diff[s_] = max(diff[s_], float(np.max(np.abs(v @ amp - f[j]))))
                q.put((ps, top, mid, frac, own, win, nwin, acc, cnt, diff, vm))
            ctx = mp.get_context("fork")
            q = ctx.Queue()
            allp = np.arange(len(P))
            parts = [allp[i::workers] for i in range(workers)]
            procs = [ctx.Process(target=chunk, args=(part, q)) for part in parts]
            for pr in procs:
                pr.start()
            got = [q.get() for _ in procs]
            for pr in procs:
                pr.join()
            top = np.zeros((nsh, len(P))); mid = np.zeros((nsh, len(P))); frac = np.zeros((nsh, len(P))); own = np.full((nsh, len(P)), np.nan)
            win = np.zeros((nsh, 8)); nwin = 0; acc = np.zeros(nsh); cnt = 0; diff = np.zeros(nsh); vm = np.zeros(nsh)
            for ps, t_, m_, f_, o_, w_, n_, a_, c_, d_, v_ in got:
                top[:, ps], mid[:, ps], frac[:, ps], own[:, ps] = t_, m_, f_, o_
                win += w_; nwin += n_; acc += a_; cnt += c_; diff = np.maximum(diff, d_); vm += v_
            sc = full / N
            top *= sc; mid *= sc; own *= sc; win *= sc / max(nwin, 1); diff *= sc
            print(f"\na write every {spacing:g} pulse lengths, set {seed}, {nw} writes, {len(P) - nw} other places, grid {dtg / w:.2f} widths" + (", the other places' pulses at random times" if shuffle else ""))
            print("   pulse                  targets written   weakest target (at its own moment)   lost: which writes   worst place   past 0.4   past 0.36   places: half below, 9 in 10, 99 in 100, 999 in 1000   typical field   50 highest places, top in the first quarter / middle half / last quarter   laid-on against plain sum   worst place in the middle half of the stream's time (past 0.4)")
            for s_ in range(nsh):
                a, b = top[s_, :nw], top[s_, nw:]
                qq = np.quantile(b, [0.5, 0.9, 0.99, 0.999])
                hi50 = np.argsort(b)[-50:]
                fr = frac[s_, nw:][hi50]
                lost = [int(i) for i in np.nonzero(a < 0.4)[0]]
                print(f"   {names[s_]:22s} {int((a >= 0.4).sum()):3d} of {nw}        {a.min():.3f} ({np.nanmin(own[s_, :nw]):.3f})                       {str(lost) if lost else '-':20s} {b.max():.3f}         {int((b >= 0.4).sum()):4d}       {int((b >= 0.36).sum()):4d}       {qq[0]:.3f}, {qq[1]:.3f}, {qq[2]:.3f}, {qq[3]:.3f}                          {sc * np.sqrt(acc[s_] / cnt):.4f}          {int((fr < 0.25).sum()):2d} / {int(((fr >= 0.25) & (fr < 0.75)).sum()):2d} / {int((fr >= 0.75).sum()):2d}                                               {diff[s_]:.1e}                    {mid[s_, nw:].max():.3f} ({int((mid[s_, nw:] >= 0.4).sum())})")
            print("   mean field at 300 places, in eight equal parts of the time the stream's pulses reach the place:")
            for s_ in range(nsh):
                print(f"   {names[s_]:22s} " + "  ".join(f"{v:+.4f}" for v in win[s_]) + f"     middle half: {win[s_, 2:6].mean():+.4f}, swing about the place's mean there {sc * np.sqrt(vm[s_] / max(nwin, 1)):.4f}", flush=True)


def uneven_cells_and_the_timing(part="rays", seeds=(155, 11, 170), cells=(2.0, 3.0, 4.0), block=100.0, h=0.02,
                                ppw=6, dt_factor=0.6, wave_targets=20, workers=2, margin=4.0, sponge=10.0,
                                window=(-12.0, 16.0), eps=1e-3):
    """H170: cells that differ one from the next. H155 carried every sender's pulse along its path
    with the block's mean speed, and closed with a claim from memory, untested: 'a rough count of
    how waves pass an uneven medium gives a loss under 1 % at a contrast of 4 % between cells'.
    Here the cells (cubes 2, 3 and 4 pulse widths across, the spacings of H156) each have their
    own speed. Two kinds of block: (i) random cells, the slowness of a cell 1 + delta xi with xi
    drawn evenly between -sqrt(3) and sqrt(3) (rms 1), delta from 0.2 to 20 %; and as in H155's
    half-written block, every cell written or not at random (slowness sqrt(1 + g chi), chi 0.1944
    empty and 0.0498 written, H155 (a); the contrast is then 0.036 g); (ii) the block written in
    one half and empty in the other (the plane through the middle). Only the speed is taken here:
    the grains' own frequency and friction (H155 (c)) are left out, so the losses below are on top
    of those. The senders time their pulses for one speed (the block's mean slowness, which is
    what H155's 'one speed, measured by a pulse sent across' gives at best), or (C) for the
    straight-path travel times worked out from the known map of what is written, or (B) for each
    sender's own travel time measured (a pulse sent from the sender to the target and the time of
    its top taken). The largest sum at the target over time, as a share of the even block's (the
    pulse of H115, two-signed, one width wide), mean and weakest over the targets.
    Two ways of carrying the pulses. (1) Rays: the travel time summed through the cells along the
    straight path, in the block of H115 (98 senders on the faces, forty targets in the middle half,
    sets 155, 11, 170; each pulse then arrives whole, only early or late). (2) The full wave in a
    square of the same size (finite differences, 96 senders on the edges, six targets a set): the
    scalar wave equation with the cells' speeds, a short source at the target and the senders
    listening (the same by reciprocity), against the same run in the even block; this has the
    scattering, the bending of the paths and the healing of the wave fronts. Checked with 6, 8 and
    10 grid points a pulse width and a time step half as long.
    Predictions, written before the run, by hand. (1) Rays, random cells, timed for the mean: a
    path's timing error is delta times sqrt(beta a L) (a the cell, L the path, both in widths),
    beta 0.6 to 0.9; the share at a target is about 1 / (1 + sigma^2) with sigma^2 the spread of
    its senders' errors in widths squared (for this pulse exactly so if the errors fall as a bell);
    so a tenth is lost at delta = 3.4 % for cells 2 widths across, 2.7 % for 3 and 2.4 % for 4
    (each within 20 %), and at delta = 4 % the share is 0.75 to 0.90: the remembered 'under 1 %'
    is refuted by ten times or more. The weakest target loses 1.2 to 2 times the mean's loss.
    (2) The path length: a block twice as large (paths twice as long) lowers the delta for a tenth
    by sqrt(2), within 10 %; half as large raises it as much. (3) H155's half-written block with
    its cells written at random, timed for the block as it is: a tenth lost at g = 0.65 to 0.95
    (cells 4 to 2 widths), so the cells, not the grains' frequency (2.18 in H155), set the limit.
    (4) One half written, one empty, timed for the mean: a tenth lost at g = 0.1 to 0.4. (5) The
    full wave, random cells: each path's timing error is smaller than the straight path's, rms
    0.6 to 0.9 of it (the wave front heals behind cells smaller than the zone it feels, some 15
    widths), but the sum loses nearly as much as the rays give: 0.6 to 1.1 times the rays' loss at
    the same delta and cells, since what healing takes from the timing it gives to the heights of
    the pulses, and the sum over many senders is the mean wave either way. (6) Timing for the
    straight paths through the known map (C) wins back a third to two thirds of the loss in the
    full wave for random cells, and in the half-written block brings the share to 0.98 or more at
    g = 1 (the paths bend little at a contrast of 7 %). (7) Each sender's travel time measured (B)
    wins back half to nine tenths of the loss for random cells (left: the heights and shapes of the
    pulses), and 0.98 or more in the half-written block. (8) The grid: the shares at 6, 8 and 10
    points a width and the shorter time step agree within 0.01.
    After the convergence run (written after it, not a prediction): a run takes 2.5 s, so the wave
    runs take twenty targets a set, not six; and since the measured delays of the wave did not
    follow the straight-path ones for cells 3 wide (correlation -0.09), cells 10 and 20 widths wide
    are added as a check of the code: there the rays should hold (the cell larger than the zone).
    After the runs: (1) holds (a tenth at delta = 3.0, 2.5, 2.2 %; at 4 % the share is 0.84, 0.78,
    0.74, the last a little under 0.75); the remembered claim is refuted (16 to 27 % lost at 4 %).
    (2) holds; (3) holds for cells 2 and 3, 0.63 for 4 (foretold at least 0.65); (4) holds (0.17).
    (5) half refuted: the wave's delays are 0.73 to 1.04 of the straight path's at delta up to 2 %
    but 1.3 to 2.1 times them from 5 %, and they follow them only weakly (0.2 to 0.4, then none);
    the sum loses 1.00 to 1.27 times what the rays lose. (6) refuted for random cells (C loses
    more than A in all 16 cases), holds for the half-written block (0.993). (7) wins back 47 to
    77 % (twice just under half); 0.997 half-written. (8) holds (within 0.003).
    Parts: 'rays' (the block of H115, and the square of the wave runs with rays only), 'converge',
    'waveR' (random cells), 'waveS' (half written), 'small' (a tiny local check of the code)."""
    import time as time_
    import multiprocessing as mp
    if len(sys.argv) > 2 and sys.argv[1] == "uneven_cells_and_the_timing":
        part = sys.argv[2]
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    chi_e, chi_w = 0.1944, 0.0498                                    # H155 (a): chi at rest, empty and written
    n_e = lambda g: np.sqrt(1 + g * chi_e)
    n_w = lambda g: np.sqrt(1 + g * chi_w)

    def share_of_delays(tau):
        """largest over time of the mean of the pulses, each late by tau (widths)"""
        tau = np.asarray(tau, float) - np.median(tau)
        t = np.arange(tau.min() - 3.0, tau.max() + 3.0, 0.02)
        f = np.zeros(len(t))
        for i0 in range(0, len(t), 400):
            f[i0:i0 + 400] = shape(t[i0:i0 + 400, None] - tau[None, :]).mean(axis=1)
        i = min(max(int(np.argmax(f)), 1), len(t) - 2)
        a_, b_, c_ = f[i - 1], f[i], f[i + 1]
        return b_ - (c_ - a_) ** 2 / (8 * (a_ - 2 * b_ + c_))

    def tenth(xs, ys):
        ys = np.asarray(ys)
        below = np.flatnonzero(ys < 0.9)
        if not len(below) or below[0] == 0:
            return float("nan")
        i = below[0]
        return xs[i - 1] * (xs[i] / xs[i - 1]) ** ((ys[i - 1] - 0.9) / (ys[i - 1] - ys[i]))

    def cell_map(B, a, seed, dim, kind):
        """random cells of side a over [0, B]^dim, offset at random; xi rms 1. Returns the lookup
        (points outside the block take the value at the nearest point of it) and the block's mean"""
        rng = np.random.default_rng(seed)
        nc = int(np.ceil(B / a)) + 2
        off = a * rng.random(dim)
        if kind == "uniform":
            xi = rng.uniform(-np.sqrt(3), np.sqrt(3), (nc,) * dim)
        else:
            xi = rng.choice([-1.0, 1.0], (nc,) * dim)
        mean = xi
        for d in range(dim):                                        # the block's volume mean, cell by cell
            e = np.arange(nc + 1) * a - off[d]
            wd = np.clip(np.minimum(e[1:], B) - np.maximum(e[:-1], 0), 0, None)
            mean = np.tensordot(wd, mean, axes=(0, 0)) / wd.sum()
        def look(P):
            idx = np.floor((np.clip(P, 0, B) + off) / a).astype(int)
            return xi[tuple(idx[..., d] for d in range(dim))]
        return look, float(mean)

    def xi_integral(P0, P1, look, step):
        """the integral of xi along the straight paths from P0 to each row of P1 (midpoint rule)"""
        L = np.linalg.norm(P1 - P0[None], axis=1)
        M = int(np.ceil(L.max() / step))
        out = np.zeros(len(P1))
        for k0 in range(0, M, 800):
            fr = (np.arange(k0, min(M, k0 + 800)) + 0.5) / M
            out += look(P0[None, None, :] + fr[None, :, None] * (P1 - P0[None])[:, None, :]).sum(axis=1)
        return out * L / M

    def half_share(P0, P1, B):
        """the share of each straight path from P0 to P1 that lies at x < B/2 (the written half)"""
        x0, x1 = P0[0], P1[:, 0]
        with np.errstate(divide="ignore", invalid="ignore"):
            ts = np.clip((B / 2 - x0) / (x1 - x0), 0, 1)
        f = np.where(x1 > x0, ts, 1 - ts)
        return np.where(np.abs(x1 - x0) < 1e-12, float(x0 < B / 2), f)

    def senders(B, dim):
        if dim == 3:
            g_ = np.linspace(0, 1, 5)
            S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
        else:
            g_ = np.linspace(0, 1, 25)
            S = np.array([[x_, y_] for x_ in g_ for y_ in g_ if min(x_, y_) == 0 or max(x_, y_) == 1], float)
        return S * B

    def targets(seed, n, dim, B):
        rng = np.random.default_rng(seed)
        return (0.25 + 0.5 * rng.random((40, dim)))[:n] * B

    def ray_part(B=block, dim=3, nt=40, sds=seeds, cs=cells, quiet=False):
        """per seed and cell size: the unit timing errors tau / delta (timed for the mean)"""
        S = senders(B, dim)
        out = {}
        for seed in sds:
            T = targets(seed, nt, dim, B)
            for a in cs:
                look, mean = cell_map(B, a, 1000 * seed + int(10 * a), dim, "uniform")
                U = np.array([xi_integral(T[k], S, look, h) - mean * np.linalg.norm(S - T[k], axis=1) for k in range(nt)])
                out[(seed, a)] = U
        L = np.array([[np.linalg.norm(S - targets(seed, nt, dim, B)[k], axis=1) for k in range(nt)] for seed in sds])
        return out, L

    deltas = np.geomspace(0.002, 0.2, 41)
    show = (0.005, 0.01, 0.02, 0.03, 0.04, 0.05, 0.07, 0.1)

    def share_table(U, dl=deltas):
        return np.array([[share_of_delays(d * u) for u in U] for d in dl])   # (deltas, targets)

    if part in ("rays", "small"):
        B0 = block if part == "rays" else 30.0
        nt0 = 40 if part == "rays" else 4
        sds = seeds if part == "rays" else seeds[:2]
        t0 = time_.time()
        print(f"(1) rays in the block of H115 ({B0:g} pulse widths across, 98 senders, {nt0} targets a set), random cells, timed for the block's mean slowness")
        U, L = ray_part(B0, 3, nt0, sds)
        print(f"    paths {L.min():.1f} to {L.max():.1f} widths, mean {L.mean():.1f}; at one target they spread by {L.std(axis=2).mean():.1f} (rms)")
        print("    delta (rms contrast between cells):    " + "  ".join(f"{d:6.3f}" for d in show) + "    a tenth lost at delta")
        tenths = {}
        for a in cells:
            for seed in sds:
                sh = share_table(U[(seed, a)])
                tenths[(seed, a)] = tenth(deltas, sh.mean(axis=1))
                pick = [int(np.argmin(np.abs(deltas - d))) for d in show]
                print(f"    cells {a:g} wide, set {seed:3d}, mean:          " + "  ".join(f"{sh[i].mean():6.3f}" for i in pick) + f"    {tenths[(seed, a)]:.4f}")
                print(f"                       weakest:            " + "  ".join(f"{sh[i].min():6.3f}" for i in pick) + f"    {tenth(deltas, sh.min(axis=1)):.4f}")
            Ua = np.concatenate([U[(s, a)] for s in sds])
            sig2 = np.mean(Ua.var(axis=1))
            print(f"        spread of the unit errors at a target, mean of sigma^2/delta^2: {sig2:.1f};  1/(1+sigma^2) gives a tenth at delta = {np.sqrt(1 / 9 / sig2):.4f}", flush=True)
        print("    a path's error against its length: variance of tau/delta (the target's mean taken off), over a L, by length (widths)")
        bins = (0, 40, 60, 80, 100, 200)
        Lall = np.concatenate([L[j] for j in range(len(sds))])
        for a in cells:
            Ua = np.concatenate([U[(s, a)] for s in sds])
            dev = Ua - Ua.mean(axis=1, keepdims=True)
            row = []
            for lo, hi in zip(bins[:-1], bins[1:]):
                m = (Lall >= lo) & (Lall < hi)
                row.append(np.mean(dev[m] ** 2) / (a * Lall[m].mean()) if m.any() else float("nan"))
            print(f"        cells {a:g}: beta for L in " + ", ".join(f"[{lo},{hi})" for lo, hi in zip(bins[:-1], bins[1:])) + ": " + "  ".join(f"{b_:.3f}" for b_ in row))
        print(f"    ({time_.time() - t0:.0f} s)", flush=True)
        # the step along the path
        hh = h
        def step_check():
            S = senders(B0, 3); T = targets(sds[0], nt0, 3, B0)
            look, mean = cell_map(B0, 3.0, 1000 * sds[0] + 30, 3, "uniform")
            a1 = np.array([xi_integral(T[k], S, look, hh) for k in range(nt0)])
            a2 = np.array([xi_integral(T[k], S, look, hh / 2) for k in range(nt0)])
            return np.max(np.abs(a1 - a2))
        print(f"    step along the path {h} against {h / 2}: largest difference of a path's integral of xi {step_check():.4f} widths (times delta)")
        # (2) the path length
        print("(2) the block's size (paths in proportion), cells 3 wide: a tenth lost at delta, by set")
        for Bs in ((B0 / 2, B0, 2 * B0) if part == "rays" else (B0 / 2, B0)):
            Ub, Lb = ray_part(Bs, 3, nt0, sds[:2], cs=(3.0,))
            ts = [tenth(deltas, share_table(Ub[(s, 3.0)]).mean(axis=1)) for s in sds[:2]]
            print(f"    block {Bs:5.0f} widths (mean path {Lb.mean():5.1f}): " + "  ".join(f"{t_:.4f}" for t_ in ts) + f";  times sqrt(block/{B0:g}): " + "  ".join(f"{t_ * np.sqrt(Bs / B0):.4f}" for t_ in ts), flush=True)
        # (3) written at random, (4) one half written
        gs = np.geomspace(0.01, 10.0, 41)
        gshow = (0.03, 0.1, 0.2, 0.3, 0.5, 1.0, 2.0, 5.0)
        gpick = [int(np.argmin(np.abs(gs - g))) for g in gshow]
        print("(3) H155's half-written block, each cell written or not at random, timed for the block as it is (its mean slowness): share")
        print("    g:                                     " + "  ".join(f"{g:6.2f}" for g in gshow) + "    a tenth lost at g")
        S = senders(B0, 3)
        for a in cells:
            for seed in sds[:2]:
                T = targets(seed, nt0, 3, B0)
                look, mean = cell_map(B0, a, 2000 * seed + int(10 * a), 3, "binary")
                Ub = np.array([xi_integral(T[k], S, look, h) - mean * np.linalg.norm(S - T[k], axis=1) for k in range(nt0)])
                sh = np.array([[share_of_delays((n_e(g) - n_w(g)) / 2 * u) for u in Ub] for g in gs])
                print(f"    cells {a:g} wide, set {seed:3d}, mean:          " + "  ".join(f"{sh[i].mean():6.3f}" for i in gpick) + f"    {tenth(gs, sh.mean(axis=1)):.3f}")
                print(f"                       weakest:            " + "  ".join(f"{sh[i].min():6.3f}" for i in gpick) + f"    {tenth(gs, sh.min(axis=1)):.3f}", flush=True)
        print(f"    rms contrast between cells (n_e - n_w)/(n_e + n_w) at g = 0.1, 1: {(n_e(0.1) - n_w(0.1)) / (n_e(0.1) + n_w(0.1)):.4f}, {(n_e(1) - n_w(1)) / (n_e(1) + n_w(1)):.4f}")
        print("(4) one half written (x < half), the other empty, timed for the block's mean slowness (straight paths)")
        print("    g:                                     " + "  ".join(f"{g:6.2f}" for g in gshow) + "    a tenth lost at g")
        for seed in sds:
            T = targets(seed, nt0, 3, B0)
            Uh = np.array([np.linalg.norm(S - T[k], axis=1) * (half_share(T[k], S, B0) - 0.5) for k in range(nt0)])
            sh = np.array([[share_of_delays((n_w(g) - n_e(g)) * u) for u in Uh] for g in gs])
            print(f"    set {seed:3d}, mean:                      " + "  ".join(f"{sh[i].mean():6.3f}" for i in gpick) + f"    {tenth(gs, sh.mean(axis=1)):.3f}")
            print(f"             weakest:                    " + "  ".join(f"{sh[i].min():6.3f}" for i in gpick) + f"    {tenth(gs, sh.min(axis=1)):.3f}")
            print(f"             spread of the paths' (written share - 1/2) L at a target, rms: {Uh.std(axis=1).mean():.1f} widths", flush=True)
        # the square of the wave runs, rays only
        print(f"(1') rays in the square of the wave runs ({B0:g} widths, 96 senders on the edges, 40 targets a set): a tenth lost at delta, mean of the targets")
        U2, L2 = ray_part(B0, 2, nt0, sds[:2])
        for a in cells:
            ts = [tenth(deltas, share_table(U2[(s, a)]).mean(axis=1)) for s in sds[:2]]
            print(f"    cells {a:g}: " + "  ".join(f"{t_:.4f}" for t_ in ts) + f"   (paths mean {L2.mean():.1f}, spread at a target {L2.std(axis=2).mean():.1f})")
        S2 = senders(B0, 2)
        for seed in sds[:2]:
            T = targets(seed, nt0, 2, B0)
            Uh = np.array([np.linalg.norm(S2 - T[k], axis=1) * (half_share(T[k], S2, B0) - 0.5) for k in range(nt0)])
            sh = np.array([np.mean([share_of_delays((n_w(g) - n_e(g)) * u) for u in Uh]) for g in gs])
            print(f"    one half written, set {seed}: a tenth lost at g = {tenth(gs, sh):.3f}")
        print(f"    ({time_.time() - t0:.0f} s)", flush=True)
        if part == "rays":
            return

    # ---------------- the full wave, in a square ----------------
    def wave_setup(pp, B):
        lo = -(margin + sponge)
        n = int(round((B + 2 * (margin + sponge)) * pp)) + 1
        dx = 1.0 / pp
        x = lo + dx * np.arange(n)
        d = np.clip(np.maximum(-margin - x, x - B - margin), 0, None) / sponge
        sig1 = (13.5 / sponge) * d ** 2
        sig = sig1[:, None] + sig1[None, :]
        return x, dx, sig

    def snap(P, x, dx):
        idx = np.rint((P - x[0]) / dx).astype(int)
        return idx, x[0] + dx * idx

    def medium(spec, seed, X, Y, B):
        kind, a, v = spec
        if kind == "even":
            return np.full(X.shape, v), v
        if kind == "uniform":
            look, mean = cell_map(B, a, 1000 * seed + int(10 * a), 2, "uniform")
            return 1 + v * look(np.stack([X, Y], axis=-1)), 1 + v * mean
        sw, se = n_w(v), n_e(v)
        return np.where(np.clip(X, 0, B) < B / 2, sw, se), (sw + se) / 2

    def ray_times(spec, seed, P0, P1, B):
        kind, a, v = spec
        L = np.linalg.norm(P1 - P0[None], axis=1)
        if kind == "even":
            return v * L
        if kind == "uniform":
            look, mean = cell_map(B, a, 1000 * seed + int(10 * a), 2, "uniform")
            return L + v * xi_integral(P0, P1, look, h)
        f = half_share(P0, P1, B)
        return L * (n_w(v) * f + n_e(v) * (1 - f))

    def simulate(slow, src_ij, rec_ij, dx, dt, nsteps, sig):
        den = 1 + sig * dt
        A = (2 / den).astype(np.float32)
        Bn = (-(1 - sig * dt) / den).astype(np.float32)
        Cc = (((dt / dx) / slow) ** 2 / den).astype(np.float32)
        u0 = np.zeros(slow.shape, np.float32); u1 = np.zeros_like(u0); lap = np.zeros_like(u0); tmp = np.zeros_like(u0)
        Lp, Ti = lap[1:-1, 1:-1], tmp[1:-1, 1:-1]
        si, sj = src_ij
        ri, rj = rec_ij
        cs = float(Cc[si, sj])
        out = np.zeros((nsteps, len(ri)), np.float32)
        for n in range(nsteps):
            np.add(u1[2:, 1:-1], u1[:-2, 1:-1], out=Lp)
            Lp += u1[1:-1, 2:]
            Lp += u1[1:-1, :-2]
            np.multiply(u1[1:-1, 1:-1], 4.0, out=Ti)
            Lp -= Ti
            lap *= Cc
            u0 *= Bn
            np.multiply(u1, A, out=tmp)
            u0 += tmp
            u0 += lap
            u0[si, sj] += cs * np.exp(-(n * dt - 3.0) ** 2 / (2 * 0.25))   # the source: a short bell, 0.5 wide
            out[n] = u0[ri, rj]
            u0, u1 = u1, u0
        return out

    def process(rec, rec0, t_ref, dt, cA, cC, win=window, ep=eps):
        Ns = rec.shape[1]
        nwin = int(round((win[1] - win[0]) / dt))
        nfft = 1 << int(np.ceil(np.log2(8 * nwin)))
        j = np.arange(nwin)
        taper = np.minimum(1.0, np.minimum(j, nwin - 1 - j) * dt / 2.0)
        taper = 0.5 - 0.5 * np.cos(np.pi * taper)
        n_lo = np.rint((t_ref + win[0]) / dt).astype(int)
        if n_lo.min() < 0 or n_lo.max() + nwin > rec.shape[0]:
            return {"A": float("nan"), "C": float("nan"), "B": float("nan")}, None
        r = np.array([rec[n_lo[i]:n_lo[i] + nwin, i] for i in range(Ns)], float) * taper
        r0 = np.array([rec0[n_lo[i]:n_lo[i] + nwin, i] for i in range(Ns)], float) * taper
        R, R0 = np.fft.rfft(r, nfft, axis=1), np.fft.rfft(r0, nfft, axis=1)
        reg = (ep * np.abs(R0).max(axis=1, keepdims=True)) ** 2
        H = R * np.conj(R0) / (np.abs(R0) ** 2 + reg)
        tt = dt * (np.arange(nfft) - nfft // 2)
        Sp = np.fft.rfft(np.fft.ifftshift(shape(tt)))
        om = 2 * np.pi * np.fft.rfftfreq(nfft, dt)
        def top(y, near=None):
            y = np.fft.fftshift(y)
            if near is None:
                i = int(np.argmax(y))
            else:
                m = np.abs(tt - near) < 1.0
                i = int(np.flatnonzero(m)[np.argmax(y[m])])
            a_, b_, c_ = y[i - 1], y[i], y[i + 1]
            den_ = a_ - 2 * b_ + c_
            return b_ - (c_ - a_) ** 2 / (8 * den_), tt[i] + dt * (a_ - c_) / (2 * den_)
        each = np.fft.irfft(Sp[None] * H, nfft, axis=1)
        tops = np.array([top(y) for y in each])                       # height and time of each sender's top
        sh = {}
        for name, c in (("A", cA), ("C", cC), ("B", tops[:, 1])):
            Y = np.sum(Sp[None] * H * np.exp(1j * om[None] * c[:, None]), axis=0) / Ns
            sh[name] = top(np.fft.irfft(Y, nfft))[0]
        return sh, tops

    def wave_part(which, pps, dtfs, sds, nt, B, nwk=workers):
        specs = {"R": [("uniform", 3.0, 0.01), ("uniform", 3.0, 0.02), ("uniform", 3.0, 0.05), ("uniform", 3.0, 0.10), ("uniform", 2.0, 0.02), ("uniform", 2.0, 0.05),
                       ("uniform", 4.0, 0.02), ("uniform", 4.0, 0.05), ("uniform", 10.0, 0.02), ("uniform", 20.0, 0.02)],
                 "S": [("half", 0.0, 0.1), ("half", 0.0, 0.3), ("half", 0.0, 1.0)],
                 "C": [("uniform", 3.0, 0.05), ("half", 0.0, 1.0)]}[which]
        S2 = senders(B, 2)
        tasks = [(seed, k, pp, dtf) for pp, dtf in zip(pps, dtfs) for seed in sds for k in range(nt)]
        def run_task(task):
            seed, k, pp, dtf = task
            x, dx, sig = wave_setup(pp, B)
            X, Y = np.meshgrid(x, x, indexing="ij")
            (ti, P0) = snap(targets(seed, nt, 2, B)[k], x, dx)
            (si, P1) = snap(S2, x, dx)
            L = np.linalg.norm(P1 - P0[None], axis=1)
            pairs = []
            for sp in specs:
                ref = ("even", 0.0, 1.0) if sp[0] == "uniform" else ("even", 0.0, (n_w(sp[2]) + n_e(sp[2])) / 2)
                pairs.append((sp, ref))
            meds = {}
            for sp, ref in pairs:
                for m_ in (sp, ref):
                    if m_ not in meds:
                        meds[m_] = medium(m_, seed, X, Y, B)
            smin = min(float(s_.min()) for s_, _ in meds.values())
            dt = dtf * dx * smin
            smax = max(ref[2] for _, ref in pairs)
            nsteps = int(np.ceil((3.0 + smax * L.max() + max(window[1], 24.0) + 2.0) / dt))
            recs, secs = {}, 0.0
            for m_, (s_, _) in meds.items():
                t1 = time_.time()
                recs[m_] = simulate(s_, tuple(ti), (si[:, 0], si[:, 1]), dx, dt, nsteps, sig)
                secs += time_.time() - t1
            res = {}
            for sp, ref in pairs:
                sbar = meds[sp][1]
                t_ref = 3.0 + ref[2] * L - dt                         # out[n] is the wave at (n + 1) dt
                cA = (sbar - ref[2]) * L
                cC = ray_times(sp, seed, P0, P1, B) - ref[2] * L
                sh, tops = process(recs[sp], recs[ref], t_ref, dt, cA, cC)
                sh2, _ = process(recs[sp], recs[ref], t_ref, dt, cA, cC, win=(-16.0, 24.0), ep=eps / 10)
                sh0, _ = process(recs[ref], recs[ref], t_ref, dt, 0 * L, 0 * L)
                res[sp] = dict(sh=sh, sh2=sh2, sh0=sh0, tops=tops, cA=cA, cC=cC, ray=share_of_delays(cC - cA), L=L)
            return task, res, secs, len(meds), nsteps, len(x)
        nw = max(1, min(nwk, len(tasks)))
        results = []
        if nw == 1:
            for tk in tasks:
                results.append(run_task(tk))
        else:
            ctx = mp.get_context("fork")
            q = ctx.Queue()
            def work(my):
                for tk in my:
                    q.put(run_task(tk))
            cost = lambda tk: tk[2] ** 3 / tk[3]
            order = sorted(tasks, key=cost, reverse=True)
            load, mine = [0.0] * nw, [[] for _ in range(nw)]
            for tk in order:                                          # the heavy ones first, to the lighter worker
                w_ = int(np.argmin(load)); mine[w_].append(tk); load[w_] += cost(tk)
            procs = [ctx.Process(target=work, args=(mine[w_],)) for w_ in range(nw)]
            for p_ in procs:
                p_.start()
            for _ in tasks:
                results.append(q.get())
            for p_ in procs:
                p_.join()
        results.sort(key=lambda r_: r_[0])
        for task, res, secs, nm, nsteps, nx in results[:1]:
            print(f"    grid {nx} x {nx}, {nsteps} steps; {secs / nm:.0f} s a run", flush=True)
        return specs, results

    def report(specs, results, label):
        groups = {}
        for task, res, secs, nm, nsteps, nx in results:
            seed, k, pp, dtf = task
            for sp in specs:
                groups.setdefault((sp, pp, dtf), []).append((seed, res[sp]))
        print(f"    {label}: share of the even block's largest sum (mean over targets; weakest); A timed for the mean slowness, C for the straight paths through the known map, B for each sender's measured time")
        for (sp, pp, dtf), lst in groups.items():
            name = f"cells {sp[1]:g}, delta {sp[2]:.2f}" if sp[0] == "uniform" else f"one half written, g {sp[2]:.1f}"
            for seed in sorted(set(s_ for s_, _ in lst)) + ["all"]:
                rs = [r_ for s_, r_ in lst if seed == "all" or s_ == seed]
                arr = lambda f: np.array([f(r_) for r_ in rs])
                A_, C_, B_, ray = arr(lambda r_: r_["sh"]["A"]), arr(lambda r_: r_["sh"]["C"]), arr(lambda r_: r_["sh"]["B"]), arr(lambda r_: r_["ray"])
                A2 = arr(lambda r_: r_["sh2"]["A"])
                ch = arr(lambda r_: r_["sh0"]["A"])
                dw = [r_["tops"][:, 1] - r_["tops"][:, 1].mean() for r_ in rs]
                dr = [r_["cC"] - r_["cA"] - np.mean(r_["cC"] - r_["cA"]) for r_ in rs]
                rw, rr = np.sqrt(np.mean(np.concatenate(dw) ** 2)), np.sqrt(np.mean(np.concatenate(dr) ** 2))
                rd = np.sqrt(np.mean(np.concatenate([a_ - b_ for a_, b_ in zip(dw, dr)]) ** 2))
                cor = np.corrcoef(np.concatenate(dw), np.concatenate(dr))[0, 1]
                hts = arr(lambda r_: r_["tops"][:, 0].mean())
                tag = f"set {seed}" if seed != "all" else "all  "
                print(f"    {name:26s} ppw {pp:2d} dt {dtf:.2f} {tag:8s} rays {ray.mean():.3f} ({ray.min():.3f})  wave A {A_.mean():.3f} ({A_.min():.3f})  C {C_.mean():.3f} ({C_.min():.3f})  B {B_.mean():.3f} ({B_.min():.3f})"
                      f" | delays rms: wave {rw:.3f}, rays {rr:.3f}, apart {rd:.3f}, corr {cor:.3f} | mean height of a pulse {hts.mean():.3f} | A with the wider window {A2.mean():.3f}; even against even {ch.min():.4f}", flush=True)

    if part == "small":
        sp_, rs_ = wave_part("C", (4,), (0.6,), seeds[:1], 2, 30.0, nwk=1)
        report(sp_, rs_, "small check, block 30 wide")
        return
    if part == "converge":
        print("(8) the grid: two targets of set 155, block of H115's size, at 6, 8, 10 points a width and a time step half as long")
        sp_, rs_ = wave_part("C", (6, 8, 10, 6), (dt_factor, dt_factor, dt_factor, dt_factor / 2), seeds[:1], 2, block)
        report(sp_, rs_, "convergence")
        return
    if part in ("waveR", "waveS"):
        if len(sys.argv) > 3 and sys.argv[1] == "uneven_cells_and_the_timing":
            wave_targets = int(sys.argv[3])
        print(f"(5) to (7) the full wave in a square {block:g} widths across, 96 senders on the edges, {wave_targets} targets a set, sets {seeds[0]} and {seeds[1]}, {ppw} points a width")
        sp_, rs_ = wave_part(part[-1], (ppw,), (dt_factor,), seeds[:2], wave_targets, block)
        report(sp_, rs_, "random cells" if part == "waveR" else "one half written")
        return


def lasting_stream_thousands_of_writes(part="all", writes=4000, seeds=(171, 17), edges=(5, 7), spacings=(6.0, 4.0, 3.0),
                                       cell=3.0, extra=1500, fine=20, procs=4, limit=None, apart=0):
    """H171: the lasting stream with thousands of writes. H131 ran 160 writes (98 senders) against
    5000 places five pulse widths or more from every target and found a write every 4 pulse lengths
    clean and every 3 the edge; "not done: thousands of writes, 218 senders". With thousands of
    writes in the middle half the targets can no longer be scattered at random and the places kept
    far from them (5000 random targets lie about 1.6 widths from their nearest on average), so the targets
    are now the cells of a store: a lattice 3 pulse widths apart in the middle half (H156's
    spacing for a stream; 16 x 16 x 16 = 4096 cells), and each write picks a cell at random, so
    cells are written once, twice or not at all. 4000 writes a set, 98 senders (5 x 5 x 5 lattice
    on the faces) and 218 (7 x 7 x 7), a write every 6, 4 and 3 pulse lengths, two sets. The places
    followed are every cell of the lattice (4096) and 1500 random places in the middle half, 5596
    in all; each place's field is followed over the whole stream (the threshold element of H131:
    no grain, a place is written when the field passes 0.4, which is 0.6 of the sum at a target;
    the field is the plain sum of every pulse, delayed and weakened as 1 / distance, H112). At each
    moment a place is given the distance to the nearest write that is meeting then (its own write;
    0.5 to 1.5 widths, inside the spot; 1.5 to 2.5, where a cell 2 widths away would be, seen only
    by the random places; about 3, the lattice's next cells; 3.5 to 5, the diagonal cells at 4.24;
    5 to 7; 7 to 10; and nothing within 10 widths, the "background" that H131's far places saw;
    a write is "meeting" at a place from 4 widths before its moment less the distance to 2 widths
    after it plus the distance, when its pulses pass there).
    Counted: targets written (field past 0.4 in the write's own moment) and the weakest; cells
    passed 0.4 at a moment not their own (a cell already written is then overwritten, if the new
    side differs from the stored one; one not yet written is turned); places past 0.4 in each
    distance band (counts of the 5596); the worst level in each band; the typical field; and, for
    the creep, the worst background level in each sixteenth of the stream and the worst so far
    after 40, 80, 160, ..., 4000 writes.
    Numerics: each pulse is laid onto a time grid 1/20 of a pulse width fine by sharing its height
    between the two nearest grid points, and the grid is then folded with the pulse's shape (H131
    laid every pulse on 48 points of a grid 1/5 of a width fine; that costs 25 times more for 4000
    writes). Checked against the plain sum, against a grid twice as coarse and twice as fine, and
    against H131's own numbers (part "check", which repeats H131's first set).
    Predictions, written before the run (the root law of H128 and H131, typical^2 = (99 / s) / 40 x
    (0.359 / senders + 0.00148), s the spacing in pulse lengths, and H131's tails carried 1.5
    decades further for 25 times the time and a few more places):
    (1) typical field (places 5 widths or more from any meeting write): 98 senders 0.046, 0.056,
    0.065 at 6, 4, 3; 218 senders 0.036, 0.044, 0.051; each within 10 %.
    (2) targets lost, of 4000: 98 senders: none at 6 (at most 1), 0 to 3 at 4, 2 to 15 at 3;
    218 senders: none at 6 and 4, 0 to 3 at 3.
    (3) background (no write meeting within 10 widths): the worst of 5596 places, 98 senders: 0.32
    to 0.36 at 6 with none past 0.4; 0.38 to 0.42 at 4 with 0 to 3 past; 0.43 to 0.49 at 3 with 2
    to 30 past. 218 senders: 0.25 to 0.29 at 6, 0.31 to 0.35 at 4, 0.35 to 0.40 at 3, none past 0.4.
    (4) cells next to a write (about 3 widths): 98 senders: 5 to 40 places past 0.4 at 6, 20 to
    100 at 4, 60 to 250 at 3; 218 senders a third to a tenth of those. Diagonal cells (3.5 to 5
    widths): 98 senders 0 to 5 at 6, 5 to 50 at 3; 218 senders 0 to 10 at 3.
    (5) creep: the pulses leave the block within 1.7 time units and swing both ways, so nothing is
    left behind. The worst background level in each sixteenth of the stream shows no trend (a
    fitted line changes by less than 0.02 over the stream, under the scatter between sixteenths),
    the typical field in each sixteenth is the same within 2 %, and the worst so far rises only as
    more moments are tried: 0.02 to 0.05 for each tenfold in writes.
    After the first run (three sets, 171, 17 and 5): targets were lost more often with a write every
    4 pulse lengths than every 3. Part "lost" split each weak target's level write by write: nearly
    every target under 0.45 had its next write (one slot later, never one earlier) going to a next
    cell 3 widths away, or to the same cell, and that write's pulses took 0.15 to 0.28 off it.
    Second run, prediction written before it: with an order rule (no write goes to the same cell
    or a cell within 3.5 widths of the cells written in the 2 slots before it; the offending writes
    drawn again, all else as in the first run), no target of 4000 is lost with a write every 4 or
    every 3 pulse lengths, 98 or 218 senders, in any of the three sets; the weakest target is over
    0.4 by the rest of the stream alone (0.40 to 0.45 for 98 senders every 3, over 0.45 otherwise);
    the cells passed 0.4 at moments not their own change by less than a fifth, since they come from
    the spot's own reach and the background, not from the order.
    After the second run: no target lost with 218 senders or with 98 every 4; one of 12 000 lost
    with 98 senders every 3 (0.396; part "lost" with apart=2: no near write, the rest of the
    stream took 0.269 off); weakest 0.432 and 0.440 in two sets of 98 every 4 (not over 0.45);
    cells hit changed by one to five."""
    import multiprocessing as mp
    from scipy.signal import oaconvolve
    w, full = 0.01, 0.4 / 0.6
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    bands = ("own write", "0.5 to 1.5", "1.5 to 2.5", "2.5 to 3.5", "3.5 to 5", "5 to 7", "7 to 10", "none within 10")
    cuts = np.array([0.5, 1.5, 2.5, 3.5, 5.0, 7.0, 10.0]) * w
    nc = int(0.5 / (cell * w)) ** 3                                   # cells in the lattice; random places come after them

    def senders_of(edge):
        g_ = np.linspace(0, 1, edge)
        return np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)

    def field(P, S, base, dTf, nw, t0, L, h):
        # the field at each place on the grid t0 + i h, built by sharing each pulse between two grid points and folding
        # with the shape; returned in units of the threshold scale (target sum = full)
        k0 = int(np.ceil(6 * w / h))
        K = shape(np.arange(-k0, int(np.ceil(4 * w / h)) + 1) * h / w)
        dp = np.tile(np.linalg.norm(P[None] - S, axis=1), nw)
        u = (base + dp - t0) / h
        i0 = u.astype(np.int64)
        fr = u - i0
        amp = dTf / dp
        D = np.bincount(i0, amp * (1 - fr), minlength=L + 2)[:L + 2] + np.bincount(i0 + 1, amp * fr, minlength=L + 2)[:L + 2]
        return oaconvolve(D, K)[k0:k0 + L] * (full / len(S)), dp, amp

    def work(job, q):
        P, S, base, dTf, nw, t0, L, h, tk, Tw, idx, cellw, seg_i, run_i = job
        out = {}
        for p in idx:
            f, _, _ = field(P[p], S, base, dTf, nw, t0, L, h)
            r = np.linalg.norm(Tw - P[p][None], axis=1)                # distance from the place to each write's target
            lab = np.full(L, 7, np.int8)
            near = np.nonzero(r < cuts[-1])[0]
            near = near[np.argsort(-r[near])]                         # farthest first, so the nearest write wins
            own = []
            for k in near:
                a = max(int((tk[k] - r[k] - 4 * w - t0) / h), 0)
                b = min(int((tk[k] + r[k] + 2 * w - t0) / h) + 1, L)
                lab[a:b] = np.searchsorted(cuts, r[k], side="right")
                if r[k] < cuts[0]:
                    own.append((k, a, b))
            tg = [(k, float(f[a:b].max())) for k, a, b in own]
            for k, a, b in own:
                lab[a:b] = 0
            mx = np.full(8, -9.0)
            ev = np.zeros(8, int)
            on = f >= 0.4
            rise = np.nonzero(on[1:] & ~on[:-1])[0] + 1
            if on[0]:
                rise = np.concatenate([[0], rise])
            for b_ in range(8):
                m = lab == b_
                if m.any():
                    mx[b_] = f[m].max()
                ev[b_] = int((lab[rise] == b_).sum())
            other = np.where(lab != 0, f, -9.0)                       # every moment not the place's own write
            back = np.where(lab == 7, f, -9.0)
            first = min([a for _, a, _ in own], default=L)
            hit_after = int(((lab[rise] != 0) & (rise > first)).sum())
            hit_before = int(((lab[rise] != 0) & (rise < first)).sum())
            far = lab >= 5
            seg_back = np.maximum.reduceat(back, seg_i)[:16]
            seg_sq = np.add.reduceat(np.where(far, f * f, 0.0), seg_i)[:16]
            seg_n = np.add.reduceat(far.astype(float), seg_i)[:16]
            run_back = np.maximum.accumulate(back)[run_i]
            run_other = np.maximum.accumulate(other)[run_i]
            out[p] = (tg, mx, ev, hit_after, hit_before, seg_back, seg_sq, seg_n, run_back, run_other, float(other.max()))
        q.put(out)

    def stream(edge, spacing, seed, nw, n_extra, fine_, place_idx=None, quiet=False):
        S = senders_of(edge)
        N = len(S)
        rng = np.random.default_rng(seed)
        side = int(0.5 / (cell * w))
        g_ = 0.25 + cell * w * (0.5 + np.arange(side)) + (0.5 - side * cell * w) / 2
        C = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_])
        cw = rng.integers(0, len(C), nw)                              # the cell each write goes to
        P = np.concatenate([C, 0.25 + 0.5 * rng.random((n_extra, 3))])
        if apart:
            # the order rule of the second run: no write goes to a cell within 3.5 widths of (or the same as) any of the
            # cells written in the `apart` slots before it; such a write is drawn again from a separate draw, so every
            # other write and every place is as in the first run
            rng2 = np.random.default_rng(seed + 1000)
            for k in range(1, nw):
                while np.min(np.linalg.norm(C[cw[max(0, k - apart):k]] - C[cw[k]][None], axis=1)) < 3.5 * w:
                    cw[k] = rng2.integers(0, len(C))
        Tw = C[cw]
        dT = np.linalg.norm(Tw[:, None, :] - S[None], axis=2)
        tk = 2.0 + spacing * w * np.arange(nw)
        base, dTf = (tk[:, None] - dT).reshape(-1), dT.reshape(-1)
        h = w / fine_
        t0 = base.min() - 1.0
        L = int((base.max() + 2.0 - t0) / h)
        seg_t = np.linspace(tk[0] + 1.8, tk[-1], 17)                 # sixteen equal parts of the time the block is full
        seg_i = np.clip(((seg_t - t0) / h).astype(int), 0, L - 1)
        run_w = np.array([n for n in (40, 80, 160, 320, 640, 1280, 2560, 5120) if n < nw] + [nw])
        run_i = np.clip(((2.0 + spacing * w * run_w + 1.8 - t0) / h).astype(int), 0, L - 1)
        run_i[-1] = L - 1
        idx_all = np.arange(len(P)) if place_idx is None else np.asarray(place_idx)
        nproc = max(1, min(procs, len(idx_all)))
        ctx = mp.get_context("fork")
        q = ctx.Queue()
        ps = [ctx.Process(target=work, args=((P, S, base, dTf, nw, t0, L, h, tk, Tw, idx_all[i::nproc], None, seg_i, run_i), q)) for i in range(nproc)]
        for pr in ps:
            pr.start()
        res = {}
        for _ in ps:
            res.update(q.get())
        for pr in ps:
            pr.join()
        idx = sorted(res)
        tg = np.full(nw, np.nan)
        for p in idx:
            if p < len(C):                                            # a random place on a cell is not the target
                for k, v in res[p][0]:
                    tg[k] = v
        mx = np.array([res[p][1] for p in idx])
        ev = np.array([res[p][2] for p in idx])
        is_cell = np.array([p < len(C) for p in idx])
        written = np.array([len(res[p][0]) > 0 for p in idx])
        hit_after = np.array([res[p][3] for p in idx])
        hit_before = np.array([res[p][4] for p in idx])
        seg_back = np.array([res[p][5] for p in idx]).max(axis=0)
        seg_typ = np.sqrt(np.array([res[p][6] for p in idx]).sum(axis=0) / np.maximum(np.array([res[p][7] for p in idx]).sum(axis=0), 1))
        run_back = np.array([res[p][8] for p in idx]).max(axis=0)
        run_other = np.array([res[p][9] for p in idx]).max(axis=0)
        typ = float(np.sqrt(np.array([res[p][6] for p in idx]).sum() / max(np.array([res[p][7] for p in idx]).sum(), 1)))
        r = dict(senders=N, spacing=spacing, seed=seed, writes=nw, places=len(idx), cells=int(is_cell.sum()),
                 tg=tg, mx=mx, ev=ev, is_cell=is_cell, written=written, hit_after=hit_after, hit_before=hit_before,
                 seg_back=seg_back, seg_typ=seg_typ, run_w=run_w, run_back=run_back, run_other=run_other, typ=typ,
                 P=P, S=S, base=base, dTf=dTf, t0=t0, L=L, h=h)
        if not quiet:
            got = tg[~np.isnan(tg)]
            sl = np.polyfit(np.arange(16), seg_back, 1)[0] * 15
            print(f"{N:3d} senders, a write every {spacing:.0f}, set {seed}{f' (order rule: no cell within 3.5 widths of the last {apart} written)' if apart else ''}: {nw} writes to {len(np.unique(cw))} of {len(C)} cells; places {len(idx)} ({int(is_cell.sum())} cells, {int((~is_cell).sum())} random)")
            print(f"   targets written {int((got >= 0.4).sum())} of {len(got)}, weakest {got.min():.3f}, under 0.45: {int((got < 0.45).sum())}, under 0.5: {int((got < 0.5).sum())};   typical field (5 widths or more from a meeting write) {typ:.4f}")
            print(f"   cells passed 0.4 at a moment not their own: {int(((hit_after + hit_before) > 0)[is_cell].sum())} of {int(is_cell.sum())} "
                  f"({int(hit_before[is_cell].sum())} passings before the cell's first write or in a cell never written, {int(hit_after[is_cell].sum())} after it: "
                  f"{int((hit_after[is_cell & written] > 0).sum())} of {int((is_cell & written).sum())} written cells hit again by others)")
            print("   band (nearest meeting write, widths):        " + "   ".join(f"{b:>15s}" for b in bands))
            print("   worst level, cells:                          " + "   ".join(f"{(mx[is_cell, b].max() if (mx[is_cell, b] > -9).any() else float('nan')):15.3f}" for b in range(8)))
            print("   worst level, random places:                  " + "   ".join(f"{(mx[~is_cell, b].max() if (mx[~is_cell, b] > -9).any() else float('nan')):15.3f}" for b in range(8)))
            print("   places past 0.4 there, cells (passings):     " + "   ".join(f"{int((ev[is_cell, b] > 0).sum()):8d} ({int(ev[is_cell, b].sum()):4d})" for b in range(8)))
            print("   places past 0.4 there, random (passings):    " + "   ".join(f"{int((ev[~is_cell, b] > 0).sum()):8d} ({int(ev[~is_cell, b].sum()):4d})" for b in range(8)))
            print("   places past 0.36, all:                       " + "   ".join(f"{int((mx[:, b] >= 0.36).sum()):15d}" for b in range(8)))
            print("   worst background in each sixteenth: " + ", ".join(f"{v:.3f}" for v in seg_back) + f"   (fitted line changes by {sl:+.3f} over the stream; scatter {np.std(seg_back):.3f})")
            print("   typical field in each sixteenth:    " + ", ".join(f"{v:.4f}" for v in seg_typ))
            print("   worst so far after " + ", ".join(str(n) for n in run_w) + " writes: background " + ", ".join(f"{v:.3f}" for v in run_back) + ";  any moment not a place's own write " + ", ".join(f"{v:.3f}" for v in run_other), flush=True)
        return r

    if part in ("all", "check"):
        # (a) H131's first set again (seed 131, a write every 6, 160 writes, 5000 places 5 widths or more from every target),
        # with this function's way of building the field: H131 had weakest target 0.542, worst place 0.273,
        # quantiles 0.165, 0.200, 0.237, 0.263, typical 0.046.
        S = senders_of(5)
        N, nw = len(S), 160
        rng = np.random.default_rng(131)
        T = 0.25 + 0.5 * rng.random((nw, 3))
        pts = 0.25 + 0.5 * rng.random((int(5000 * 1.5) + 50, 3))
        pts = pts[np.min(np.linalg.norm(pts[:, None, :] - T[None], axis=2), axis=1) > 5 * w][:5000]
        P = np.concatenate([T, pts])
        dT = np.linalg.norm(T[:, None, :] - S[None], axis=2)
        base, dTf = (2.0 + 6.0 * w * np.arange(nw)[:, None] - dT).reshape(-1), dT.reshape(-1)
        t0 = base.min() - 1.0
        for fine_ in (5, 20):
            h = w / fine_
            L = int((base.max() + 3.0 - t0) / h)
            top, top5, acc, cnt = np.zeros(len(P)), np.zeros(len(P)), 0.0, 0
            for p in range(len(P)):
                f, dp, amp = field(P[p], S, base, dTf, nw, t0, L, h)
                top[p] = f.max()
                top5[p] = f[::fine_ // 5].max()                       # on H131's own grid, 1/5 of a width
                if nw <= p < nw + 300:
                    arr = base + dp
                    lo, hi = int((arr.min() - t0) / h), int((arr.max() - t0) / h)
                    acc += np.sum(f[lo:hi] ** 2) / (full / N) ** 2 * (h / (w / 5)); cnt += (hi - lo) * h / (w / 5)
            for name, tp in (("all grid points", top), ("H131's grid", top5)):
                a, b = tp[:nw], tp[nw:]
                q_ = np.quantile(b, [0.5, 0.9, 0.99, 0.999])
                print(f"check (a), H131 set 131 every 6, grid 1/{fine_} width, max over {name}: weakest target {a.min():.3f}, worst place {b.max():.3f}, past 0.4 {int((b >= 0.4).sum())}, quantiles " + ", ".join(f"{v:.3f}" for v in q_) + f", typical {full / N * np.sqrt(acc / cnt):.4f}   (H131: 0.542, 0.273, 0, 0.165, 0.200, 0.237, 0.263, 0.046)", flush=True)
        # (b) the long stream's field against the plain sum at the 200 highest grid points of three places, and the
        # largest levels against the grid's fineness (1/10, 1/20, 1/40 of a width) at 400 places
        for edge, spacing in ((7, 3.0), (5, 6.0)):
            sub = list(range(0, nc, 41))[:100] + list(range(nc, nc + 300))
            outs = []
            for fine_ in (10, 20, 40):
                r = stream(edge, spacing, 171, writes, extra, fine_, place_idx=sub, quiet=True)
                outs.append(r)
                tgv = r["tg"][~np.isnan(r["tg"])]
                print(f"check (b), {r['senders']} senders every {spacing:.0f}, {writes} writes, {len(sub)} places, grid 1/{fine_} width: weakest of {len(tgv)} targets {tgv.min():.4f}, "
                      f"worst by band " + ", ".join(f"{(r['mx'][:, b].max() if (r['mx'][:, b] > -9).any() else float('nan')):.4f}" for b in range(8)) +
                      f", passings by band " + ", ".join(str(int(r['ev'][:, b].sum())) for b in range(8)) + f", typical {r['typ']:.5f}", flush=True)
            r = outs[1]
            worst = 0.0
            for p in (0, 1, nc):
                f, dp, amp = field(r["P"][p], r["S"], r["base"], r["dTf"], writes, r["t0"], r["L"], r["h"])
                arr = r["base"] + dp
                j = np.argsort(f)[-200:]
                plain = np.array([np.sum(amp * shape((r["t0"] + jj * r["h"] - arr) / w)) for jj in j]) * full / len(r["S"])
                worst = max(worst, float(np.max(np.abs(plain - f[j]))))
            print(f"check (b), plain sum against the laid-on field at the 200 highest points of 3 places ({r['senders']} senders, every {spacing:.0f}): largest difference {worst:.1e}", flush=True)
    if part in ("all", "lost"):
        # Added after the first run, which lost more targets with a write every 4 pulse lengths than every 3 (98 senders:
        # 2, 1, 1 against 0, 0, 2; 218 senders: 3, 0, 0 against 0, 0, 2). Every target's level in its own moment is
        # worked out again here by the plain sum (no grid), and for each weak one (under 0.45) the field at its top is
        # split write by write: its own, the largest single lowering by another write (how many writes later or earlier,
        # how far), the other writes within 6 widths, and all the rest. The same split for every target gives the
        # comparison: how often does a write have a near write close in time, and how weak is a target then?
        side = int(0.5 / (cell * w))
        g_ = 0.25 + cell * w * (0.5 + np.arange(side)) + (0.5 - side * cell * w) / 2
        C = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_])
        tt = np.arange(-4 * w, 2 * w + 1e-9, w / 20)
        print("lost part: senders, every, set; weakest by the plain sum; under 0.4; under 0.45; then each target under 0.45: "
              "level, own part, largest single lowering (writes later, widths away, part), other writes within 6 widths, the rest")
        for edge in edges:
            S = senders_of(edge)
            N = len(S)
            for spacing in spacings:
                for seed in seeds:
                    rng = np.random.default_rng(seed)
                    cw = rng.integers(0, len(C), writes)
                    if apart:                                           # the same order rule as in stream()
                        rng2 = np.random.default_rng(seed + 1000)
                        for k in range(1, writes):
                            while np.min(np.linalg.norm(C[cw[max(0, k - apart):k]] - C[cw[k]][None], axis=1)) < 3.5 * w:
                                cw[k] = rng2.integers(0, len(C))
                    Tw = C[cw]
                    dT = np.linalg.norm(Tw[:, None, :] - S[None], axis=2)
                    tk = 2.0 + spacing * w * np.arange(writes)
                    lev, own_, low, lowk, lowd, near_, rest_ = (np.zeros(writes) for _ in range(7))
                    for k in range(writes):
                        dp = np.linalg.norm(Tw[k][None] - S, axis=1)
                        arr = tk[:, None] - dT + dp[None]                  # every pulse's arrival at this target
                        jw, js = np.nonzero((arr > tk[k] - 8 * w) & (arr < tk[k] + 8 * w))
                        v = (dT[jw, js] / dp[js])[:, None] * shape((tk[k] + tt[None] - arr[jw, js][:, None]) / w)
                        tot = v.sum(axis=0)
                        i = int(np.argmax(tot))
                        part_ = np.bincount(jw, weights=v[:, i], minlength=writes) * full / N
                        lev[k] = tot[i] * full / N
                        own_[k] = part_[k]
                        others = part_.copy(); others[k] = 0.0
                        j = int(np.argmin(others))
                        low[k], lowk[k], lowd[k] = others[j], j - k, np.linalg.norm(Tw[j] - Tw[k]) / w
                        close = np.linalg.norm(Tw - Tw[k][None], axis=1) < 6 * w
                        close[k] = False
                        near_[k] = others[close].sum()
                        rest_[k] = others[~close].sum()
                    print(f"  {N:3d}  {spacing:.0f}  {seed:3d}: weakest {lev.min():.3f}; under 0.4: {int((lev < 0.4).sum())}; under 0.45: {int((lev < 0.45).sum())}", flush=True)
                    for k in np.nonzero(lev < 0.45)[0]:
                        print(f"        write {k}: level {lev[k]:.3f}, own {own_[k]:.3f}, largest lowering {lowk[k]:+.0f} writes, {lowd[k]:.2f} widths, {low[k]:+.3f}; near writes {near_[k]:+.3f}; the rest {rest_[k]:+.3f}", flush=True)
                    nb = (lowd < 3.5) & (low < -0.05)
                    print(f"        all targets: own part {np.quantile(own_, 0.01):.3f} to {own_.max():.3f} (1 % below the first); near writes' sum, 1 % and 50 % below: {np.quantile(near_, 0.01):+.3f}, {np.median(near_):+.3f}; "
                          f"the rest: {np.quantile(rest_, 0.01):+.3f}, {np.median(rest_):+.3f}, sd {np.std(rest_):.3f}; targets whose largest lowering is a next cell's write (under 3.5 widths, below -0.05): {int(nb.sum())}, "
                          f"their mean level {lev[nb].mean() if nb.any() else float('nan'):.3f}, the others' {lev[~nb].mean():.3f}; "
                          f"largest lowering by a next cell's write, by writes later: " + ", ".join(f"{d:+d}: {int((nb & (lowk == d)).sum())}" for d in range(-4, 5)), flush=True)
    if part in ("all", "stream", "small"):
        for edge in edges:
            for spacing in spacings:
                for seed in seeds:
                    if part == "small":
                        stream(edge, spacing, seed, 200, 50, fine, place_idx=list(range(0, nc, 64)) + list(range(nc, nc + 50)))
                    else:
                        stream(edge, spacing, seed, writes, extra, fine, place_idx=None if limit is None else list(range(0, nc, max(1, nc // limit))) + list(range(nc, nc + extra)))


def third_curve_first_look():
    """A first look for the test after H149 (not a test): how much of the other odd states'
    standing sum lies in the second odd state alone, and what its gap is. Supposed beforehand:
    more than half at R = 2 to 4."""
    adiabatic_coefficient(third=True, lag=True, whole=True, far=12.0, unlike=True, cut=1e-12, high=True)


def standing_part_fault():
    """H142: a fault in the standing part (H135), found and mended. The standing part of the
    second order rests on a second difference of the cloud in R, (psi(R + d) - 2 psi(R) +
    psi(R - d)) / d^2 with d = 0.01. Of the Gaussians those nearly expressible by the others are
    dropped, and where the count kept differs between R - d, R and R + d the cloud takes a small
    step that the division by d^2 blows up: with the limit at 1e-9, c2(2.5) came out 0.173
    against 0.088, and the standing part for pp-mu came out -1129, -1114, -1148, -1088 and -1605
    micro-units under five settings that should agree. Mended: one count kept across each
    difference. Predictions, written before the run: with that, c2(2.5) at the limit 1e-9 is
    0.088 within 0.002, and the standing part of pp-mu agrees within 1.5 % between the limits
    1e-10 and 1e-12 (and within 5 % at 1e-9). What the muonic ions are then left with after all
    parts (H136 said +169, +36, +14) is not foretold."""
    for cut in (1e-9, 1e-10, 1e-12):
        print(f"=== limit for dropping {cut:g}, one count kept across each difference ===")
        adiabatic_coefficient(third=True, lag=True, whole=True, far=7.0, cut=cut, same_count="count")


def standing_part_same_space():
    """H142, second part: the wobble that was left. With one count of Gaussians kept across each
    difference the standing part agreed between limits within 0.5 %, but c2(1.0) still came out
    0.0785, 0.0819, 0.0784 under the limits 1e-9, 1e-10, 1e-12. Suspected: the count is the
    same but the combinations kept are not (two nearly dependent combinations trading places
    between R - d and R + d). Second mend: the very combinations kept at the middle R are used
    at R - d and R + d as well. Predictions, written before the run: c2(1.0) is 0.0785 within
    0.0005 under all three limits, and the standing part of pp-mu is within 0.3 % of -1088
    under all three."""
    for cut in (1e-9, 1e-10, 1e-12):
        print(f"=== limit for dropping {cut:g}, the same combinations kept across each difference ===")
        adiabatic_coefficient(third=True, lag=True, whole=True, far=7.0, cut=cut)


def unlike_standing_part():
    """H139: the standing part of the unlike term. H138 took only the part of grad_R . grad_r in
    which grad_R acts on the vibration, and was left with the five HD+ levels 0.021 to 0.031
    micro-units below the foretold values, and the DT+ levels 0.002 to 0.007 below the T2+ line.
    On cloud times vibration, psi_0 u / R, the whole of it is
        (1/R) [ u' d psi_0/dz + u ( W' psi_0 - (1/R) d psi_0/dz ) ],   W' psi_0 = d^2 psi_0 / dR dz + (2/R) d^2 psi_0 / d theta dx
    (the cloud's change as the nuclei part and as their axis turns, each then differentiated along
    the direction moved), so the second order is -kappa^2 [ c'(R) u^2 + 2 b'(R) u u' + u'^2 / 2 ],
    kappa = (1/M_1 - 1/M_2)/2, with c' = sum_n s_n^2 / gap_n, b' = sum_n s_n p_n / gap_n,
    p_n = <n| d psi_0/dz>, s_n = <n| W' psi_0> - p_n / R. All by differences of shifted, parted
    and tilted clouds in the same Gaussians.
    Predictions. Written in H138 before any of this was derived: the standing and mixed parts
    amount to -0.02 to -0.03 micro-units for HD+ (v = 0 to 4) and -0.002 to -0.004 for DT+.
    Written after deriving the form and before the run: the check sum_n p_n^2 / gap_n = 1/2 (the
    sum rule H138 leaned on) holds in our Gaussians within 2 % at R = 2; and a rough figure
    (far apart W' psi_0 is half of grad^2 on an atom's cloud, for which the sum is 1/2) says c'
    is 0.3 to 0.5 and the parts only about -0.007 for HD+, so the figure written in H138 may
    well fail by a factor of 3 to 4. Both are left standing."""
    adiabatic_coefficient(third=True, lag=True, whole=True, far=7.0, unlike=True)


def unequal_nuclei():
    """H138: unequal nuclei. The chain so far was for two like nuclei of mass M. For a deuteron and
    a triton the nuclei's kinetic energy, with the electron measured from the midpoint, is
        -(1/2mu) grad_R^2 - (1/8mu) grad_r^2 - (1/2)(1/M_d - 1/M_t) grad_R . grad_r,   1/mu = 1/M_d + 1/M_t:
    the first two are those of like nuclei of mass 2 mu, and the third is new. It turns an even
    cloud into an odd one, so it gives nothing in first order; in second order its leading part is
        -(1/4)(1/M_d - 1/M_t)^2 * sum_n |<n| d/dz psi_0>|^2 / (E_n - E_0) * integral of u'^2,
    and the sum over states is exactly 1/2 (the sum rule for one electron's momentum along the
    axis), so the term is -(1/8)(1/M_d - 1/M_t)^2 <P_R^2> with nothing to compute but the
    vibration's own momentum. Predictions, written before the run: the term is -0.007 micro-units
    at v = 0, about -0.02 at v = 1 and -0.08 at v = 5; and with M -> 2 mu in the whole chain plus
    this term, published less computed for DT+ (arXiv:2507.12243, tables I and II; curve computed
    finely out to R = 7) lies on the T2+ line (the T2+ remainder taken against the level's energy)
    within 0.03 micro-units for v = 0 to 6 and within 0.06 for v = 7 to 12.

    Second part, HD+ foretold (written after DT+ was compared and before any HD+ energy was looked
    up): for a proton and a deuteron the unlike term is nine times larger per unit of momentum.
    The same chain with 2 mu and the term gives computed levels; foretold published values are
    these plus the T2+ line at that energy, within 0.03 micro-units for v = 0 to 4 (the four
    levels of H2+ and D2+ sat 0.00 to 0.015 above the line, so a miss upward of that size would
    not surprise). The unlike term itself is foretold at about -0.05 micro-units at v = 0."""
    adiabatic_coefficient(third=True, lag=True, whole=True, far=7.0)


def tritium_ladder_finer_curve():
    """H137, third part: the cause of the hops. Up the T2+ ladder the remainder (published less
    computed) runs smoothly to v = 10 and then hops by up to 0.2 micro-units between neighbours
    (-1.36, -1.23, -1.05, -1.06, -1.25, -1.23 for v = 11 to 16). Suspected cause, ours: the curve
    is computed every 0.1 in R up to 4 and only every 0.5 beyond, and the levels from v = 8 reach
    past R = 4.2. Here the curve (and a, b, c2) is computed every 0.1 out to R = 7. Predictions,
    written before the run: the hops go (neighbours from v = 8 to 16 differ by less than 0.06
    and the run is one-signed or single-turning), and the levels v = 0 to 6 move by less than
    0.02 micro-units."""
    adiabatic_coefficient(third=True, lag=True, whole=True, far=7.0)


def adiabatic_coefficient(third=False, lag=False, whole=False, far=4.0, unlike=False, step=0.1, cut=1e-10, same_count=True, high=False):
    """H122: what sets 0.4842 (open since H1 and H6). The energies of H2+, D2+ and the muonic
    molecules, less "nuclei at rest, then vibration on our own curve", came to c m/M with
    c = 0.4842 - 0.2650 sqrt(m/M); the limit is close to 1/2 (the recoil of one nucleus under the
    light particle) but below it, and what sets it was not worked out. Claim: it is the energy of
    the nuclei's motion that the light particle's cloud must follow, taken at the bond length. With
    the light particle's place counted from the midpoint of the nuclei, the terms of the kinetic
    energy left out by "nuclei at rest" are, to first order in m/M,
        (m/M) [ <-grad_R^2> + (1/4) <-grad_r^2> ],
    the first the change of the cloud as the nuclei move apart and as their axis turns, the second
    the midpoint's own motion. For two far-apart nuclei the cloud sits on one of them and both
    brackets are 1/4, together the 1/2 of an atom. At the bond length the cloud is shared and need
    not be dragged all the way. Prediction, written before the run: at R = 2.0 the bracket is
    between 0.479 and 0.489 (0.4842 within 1 %), and it tends to 0.5 at large R.
    Method: the cloud as a sum of round Gaussians on the axis (on the nuclei, and at fixed
    fractions of the distance), all integrals in closed form; <-grad_R^2> from how little the
    cloud at R - d overlaps the cloud at R + d, and at one axis the cloud turned a small angle.
    Checked by the energy against the known -0.6026342 at R = 2 (from memory) and by the limit."""
    from scipy.special import erf
    from scipy.linalg import eigh
    F0 = lambda x: np.where(x < 1e-12, 1.0, 0.5 * np.sqrt(np.pi / np.maximum(x, 1e-300)) * erf(np.sqrt(np.maximum(x, 0.0))))
    expo_n = 0.06 * 2.3 ** np.arange(14)                             # on each nucleus
    expo_x = np.array([0.08, 0.2, 0.5, 1.2, 3.0])                    # at the other places on the axis
    fr = [(-1.0, expo_n), (1.0, expo_n)] + [(f_, expo_x) for f_ in (0.0, -0.5, 0.5, -1.6, 1.6, -0.8, 0.8)]
    big_n = 0.04 * 1.9 ** np.arange(20)
    big_x = np.array([0.06, 0.15, 0.4, 1.0, 2.5, 6.0])
    fr_big = [(-1.0, big_n), (1.0, big_n)] + [(f_, big_x) for f_ in (0.0, -0.25, 0.25, -0.5, 0.5, -0.75, 0.75, -1.3, 1.3, -1.6, 1.6)]
    def basis(R, theta=0.0):
        a = np.concatenate([e_ for f_, e_ in fr])
        z = np.concatenate([np.full(len(e_), f_ * R / 2) for f_, e_ in fr])
        return a, np.stack([z * np.sin(theta), 0 * z, z * np.cos(theta)], axis=1)
    def overlap(a, A, b, B):
        p = a[:, None] + b[None]
        d2 = np.sum((A[:, None, :] - B[None]) ** 2, axis=2)
        return (np.pi / p) ** 1.5 * np.exp(-a[:, None] * b[None] / p * d2)
    def solve(R, nkeep=None, Xfix=None, state=0):
        a, A = basis(R)
        p = a[:, None] + a[None]
        mu = a[:, None] * a[None] / p
        d2 = np.sum((A[:, None, :] - A[None]) ** 2, axis=2)
        S = (np.pi / p) ** 1.5 * np.exp(-mu * d2)
        T = mu * (3 - 2 * mu * d2) * S
        P = (a[:, None, None] * A[:, None, :] + a[None, :, None] * A[None]) / p[:, :, None]
        V = 0.0
        for zc in (-R / 2, R / 2):
            V = V - 2 * np.pi / p * np.exp(-mu * d2) * F0(p * np.sum((P - np.array([0.0, 0.0, zc])) ** 2, axis=2))
        s, U = np.linalg.eigh(S)
        keep = s > cut * s.max()
        if nkeep is not None:                                         # the same count kept across a difference in R (H142)
            keep = np.arange(len(s)) >= len(s) - nkeep
        X = U[:, keep] / np.sqrt(s[keep])
        if Xfix is not None:                                          # H142, second mend: the very same combinations of Gaussians as at the middle R
            X = Xfix
            e, C = eigh(X.T @ (T + V) @ X, X.T @ S @ X)
        else:
            e, C = np.linalg.eigh(X.T @ (T + V) @ X)
        c = X @ C[:, state]
        c = c / np.sqrt(c @ S @ c) * (np.sign(c.sum()) if state == 0 else np.sign(c @ A[:, 2]))
        return e[state] + 1 / R, c @ T @ c, c, int(keep.sum())
    def bracket(R, d=0.01, th=0.01):
        E, Tk, c, nk = solve(R)
        _, _, cm, _ = solve(R - d)
        _, _, cp, _ = solve(R + d)
        am, Am = basis(R - d); ap, Ap = basis(R + d)
        radial = (1 - cm @ overlap(am, Am, ap, Ap) @ cp) / (2 * d * d)
        a0, A0 = basis(R); at, At = basis(R, th)
        turn = 2 * (1 - c @ overlap(a0, A0, at, At) @ c) / th ** 2   # <L_y^2>
        return E, Tk, radial, 2 * turn / R ** 2, nk
    print("R      energy (with 1 / R)   kinetic energy T   cloud changing with R   cloud turning with the axis   <-grad_R^2>   (1/4) <-grad_r^2> = T / 2   the bracket   functions kept")
    for R in (1.0, 1.5, 1.9, 1.997, 2.0, 2.1, 2.5, 3.0, 4.0, 6.0, 10.0, 20.0):
        E, Tk, rad, rot, nk = bracket(R)
        print(f"{R:6.3f}   {E:+.7f}          {Tk:.5f}            {rad:.5f}                 {rot:.5f}                       {rad + rot:.5f}        {Tk / 2:.5f}                    {rad + rot + Tk / 2:.4f}        {nk}", flush=True)
    for d, th in ((0.02, 0.01), (0.005, 0.01), (0.01, 0.02)):
        E, Tk, rad, rot, nk = bracket(2.0, d, th)
        print(f"at R = 2.0 with the step {d} in R and the angle {th}: the bracket {rad + rot + Tk / 2:.5f}")
    # Second part, added after the first: the bracket at the bond length came to 0.476, below the 0.484 of H6's fit and outside
    # the prediction. The fit was a line in sqrt(m/M) through three muonic ions, carried a long way to m/M = 0. The direct
    # statement has no fit in it: to first order the energy is "nuclei at rest, then vibration" plus (m/M) times the bracket
    # averaged over the vibration. Predicted before this run: with a larger set of Gaussians (curve good to a micro-unit),
    # the published energies of H2+ and D2+ are met within 2 micro-units, and the ratios (published - at rest) M/m equal the
    # averaged bracket within 0.005 for H2+ and D2+ and within 0.02 for the muonic ions.
    from scipy.interpolate import CubicSpline
    from scipy.linalg import eigh_tridiagonal
    fr[:] = fr_big
    E2, T2, r2, t2, n2 = bracket(2.0)
    print(f"larger set of Gaussians: energy at R = 2.0 {E2:+.7f} (the smaller set gave -0.6026305; from memory the exact value is -0.6026342), the bracket {r2 + t2 + T2 / 2:.5f}, functions kept {n2}")
    grid = np.concatenate([np.arange(0.3, far - step / 2, step), np.arange(far, 12.01, 0.5)])
    vals = np.array([bracket(R) for R in grid])
    U_s = CubicSpline(grid, vals[:, 0])
    B_s = CubicSpline(grid, vals[:, 2] + vals[:, 3] + vals[:, 1] / 2)
    tail = (U_s(12.0) + 0.5) * 12.0 ** 4
    U = lambda r: np.where(r < 0.3, 1 / r - 2.0, np.where(r > 12.0, -0.5 + tail / r ** 4, U_s(np.clip(r, 0.3, 12.0))))
    B = lambda r: np.where(r > 12.0, 0.5, B_s(np.clip(r, 0.3, 12.0)))
    r_min = float(min(U_s.derivative().roots(), key=lambda x_: abs(x_ - 2.0)))
    print(f"the curve's lowest point: R = {r_min:.4f}, U = {float(U_s(r_min)):.7f}; the bracket there {float(B_s(r_min)):.4f}")
    def vib(pot, M, r_max=14.0, points=14000):
        h = r_max / (points + 1)
        r = h * np.arange(1, points + 1)
        e, v = eigh_tridiagonal(1 / (M / 2 * h * h) + pot(r), np.full(points - 1, -0.5 / (M / 2 * h * h)), select="i", select_range=(0, 0))
        return float(e[0]), r, v[:, 0] ** 2
    print("system   M/m        published          nuclei at rest, then vibration   (published - that) M/m   the bracket averaged over the vibration   published - (that + average m/M), micro-units   the same with the bracket added to the curve before the vibration")
    for name, M, published in (("ppμ", tb.M_P / tb.M_MU, tb.SYSTEMS["ppμ"][2]), ("ddμ", tb.M_D / tb.M_MU, tb.SYSTEMS["ddμ"][2]), ("ttμ", tb.M_T / tb.M_MU, tb.SYSTEMS["ttμ"][2]),
                               ("H2+", tb.M_P, tb.SYSTEMS["H2+"][2]), ("D2+", tb.M_D, D2_PUBLISHED)):
        e0, r, wgt = vib(U, M)
        avg = float(np.sum(wgt * B(r)))
        e1 = vib(lambda r_: U(r_) + B(r_) / M, M)[0]
        print(f"{name:6s}  {M:9.3f}   {published:+.9f}     {e0:+.9f}                     {(published - e0) * M:.4f}                    {avg:.4f}                                     {1e6 * (published - e0 - avg / M):+9.2f}                                        {1e6 * (published - e1):+9.2f}", flush=True)
    if third:
        BR_s = CubicSpline(grid, vals[:, 2] + vals[:, 3])
        BR = lambda r: np.where(r > 12.0, 0.25, BR_s(np.clip(r, 0.3, 12.0)))
        print("H133, the reduced mass first:")
        print("system   M/m        s = 1 / (1 + m/2M)   published          s Evib[U; M + m/2]   with <-grad_R^2> added   published - that, micro-units   (H122, first order: the remainder was)   what is left as a share of (m/M)^2")
        for name, M, published in (("ppμ", tb.M_P / tb.M_MU, tb.SYSTEMS["ppμ"][2]), ("ddμ", tb.M_D / tb.M_MU, tb.SYSTEMS["ddμ"][2]), ("ttμ", tb.M_T / tb.M_MU, tb.SYSTEMS["ttμ"][2]),
                                   ("H2+", tb.M_P, tb.SYSTEMS["H2+"][2]), ("D2+", tb.M_D, D2_PUBLISHED)):
            sc, Me = 1 / (1 + 0.5 / M), M + 0.5
            ea = sc * vib(U, Me)[0]
            eb = sc * vib(lambda r_: U(r_) + BR(r_) / Me, Me)[0]
            e0, r, wgt = vib(U, M)
            old = published - e0 - float(np.sum(wgt * B(r))) / M
            print(f"{name:6s}  {M:9.3f}   {sc:.6f}             {published:+.9f}     {ea:+.9f}         {eb:+.9f}            {1e6 * (published - eb):+9.2f}                       {1e6 * old:+9.2f}                             {(published - eb) * M * M:+.3f}", flush=True)
        # A test of what was seen after the run above (the remainder is 0.054 (m/M)^1.5, the cloud's lag, which should go as
        # the nuclei's kinetic energy): the first excited vibration of H2+ and D2+, published in the same paper (Taylor, Yan,
        # Dalgarno and Babb, arXiv:physics/9811043, tables II and III; fetched 30 Nov 2026) and not used so far. In a
        # vibration with one quantum the kinetic energy is three times that of the lowest state, so the lag term is three
        # times as large, and the remainder of v = 1 less that of v = 0 (in which the curve's error drops out, if it is the
        # same over the curve) is predicted, before the run, as -2 x 0.69 = -1.4 micro-units for H2+ (between -1.0 and
        # -1.8) and -2 x 0.24 = -0.5 for D2+ (between -0.2 and -0.8). With no lag term both would be near zero.
        print("H133, the first excited vibration (published v = 1, N = 0: H2+ -0.5871556792136, D2+ -0.5916031219032):")
        print("system   grid points   computed v = 0   v = 1   published - computed: v = 0, v = 1 (micro-units)   v = 1 less v = 0   predicted from 0.054 (m/M)^1.5")
        for name, M, p0, p1 in (("H2+", tb.M_P, tb.SYSTEMS["H2+"][2], -0.5871556792136), ("D2+", tb.M_D, D2_PUBLISHED, -0.5916031219032)):
            sc, Me = 1 / (1 + 0.5 / M), M + 0.5
            for points in (14000, 28000):
                hh = 14.0 / (points + 1)
                rr = hh * np.arange(1, points + 1)
                ev = eigh_tridiagonal(1 / (Me / 2 * hh * hh) + U(rr) + BR(rr) / Me, np.full(points - 1, -0.5 / (Me / 2 * hh * hh)), select="i", select_range=(0, 1))[0]
                r0_, r1_ = 1e6 * (p0 - sc * ev[0]), 1e6 * (p1 - sc * ev[1])
                print(f"{name:6s}   {points}         {sc * ev[0]:+.10f}   {sc * ev[1]:+.10f}   {r0_:+.2f}, {r1_:+.2f}                                  {r1_ - r0_:+.2f}              {-2 * 0.054 * M ** -1.5 * 1e6:+.2f}", flush=True)
    if lag:
        def lag_a(R, d=0.01, th=0.02):
            a, A = basis(R)
            p = a[:, None] + a[None]
            mu = a[:, None] * a[None] / p
            d2 = np.sum((A[:, None, :] - A[None]) ** 2, axis=2)
            S = (np.pi / p) ** 1.5 * np.exp(-mu * d2)
            T = mu * (3 - 2 * mu * d2) * S
            Pm = (a[:, None, None] * A[:, None, :] + a[None, :, None] * A[None]) / p[:, :, None]
            V = 0.0
            for zc in (-R / 2, R / 2):
                V = V - 2 * np.pi / p * np.exp(-mu * d2) * F0(p * np.sum((Pm - np.array([0.0, 0.0, zc])) ** 2, axis=2))
            s_, Uu = np.linalg.eigh(S)
            keep = s_ > cut * s_.max()
            if same_count == "count":                                 # H142, first mend: one count of Gaussians kept at R - d, R, R + d
                nmin = min(int(keep.sum()), solve(R - d)[3], solve(R + d)[3])
                keep = np.arange(len(s_)) >= len(s_) - nmin
            else:
                nmin = None
            X = Uu[:, keep] / np.sqrt(s_[keep])
            Xf = X if same_count is True else None                    # H142, second mend: the same combinations at all three
            e, Cc = np.linalg.eigh(X.T @ (T + V) @ X)
            Cn = X @ Cc                                               # the states of the light particle at R, as columns
            _, _, cm, _ = solve(R - d, nmin, Xf)
            _, _, cp, _ = solve(R + d, nmin, Xf)
            am, Am = basis(R - d); ap, Ap = basis(R + d)
            proj = (Cn.T @ overlap(a, A, ap, Ap) @ cp - Cn.T @ overlap(a, A, am, Am) @ cm) / (2 * d)
            if whole:
                _, _, c0, _ = solve(R, nmin, Xf)
                D2 = (Cn.T @ overlap(a, A, ap, Ap) @ cp - 2 * (Cn.T @ S @ c0) + Cn.T @ overlap(a, A, am, Am) @ cm) / (d * d)
                at, At = basis(R, th)
                Ly2 = -2 * (Cn.T @ overlap(a, A, at, At) @ c0) / th ** 2          # <n|L_y^2|0> for n other than 0
                Sn = D2 - 2 * Ly2 / R ** 2                                        # L_perp^2 = 2 L_y^2 on a cloud round the axis
                gap = e[1:] - e[0]
                return (float(np.sum(proj[1:] ** 2 / gap)), float(np.sum(proj[1:] ** 2)), float(e[1] - e[0]),
                        float(np.sum(Sn[1:] ** 2 / gap)), float(np.sum(Sn[1:] * proj[1:] / gap)), float(np.sum(D2[1:] ** 2 / gap)), float(np.sum((2 * Ly2[1:] / R ** 2) ** 2 / gap)),
                        float(np.sum(proj[1:] ** 2 / gap ** 2)))
            return float(np.sum(proj[1:] ** 2 / (e[1:] - e[0]))), float(np.sum(proj[1:] ** 2)), float(e[1] - e[0])
        print("H134, the cloud's lag:")
        lg = np.array([lag_a(R) for R in grid])
        A_s = CubicSpline(grid, lg[:, 0])
        A_f = lambda r: np.where(r > 12.0, lg[-1, 0], A_s(np.clip(r, 0.3, 12.0)))
        print("R      a(R)      the states' share of d psi_0 / dR (sum of squares / radial part of <-grad_R^2>)   gap to the next state")
        for R in (1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 6.0, 10.0):
            i_ = int(np.argmin(np.abs(grid - R)))
            print(f"{grid[i_]:5.2f}   {lg[i_, 0]:.4f}    {lg[i_, 1] / vals[i_, 2]:.4f}                                                                          {lg[i_, 2]:.4f}", flush=True)
        print("system   level   computed with reduced mass and <-grad_R^2> (H133)   the lag   published - (H133), micro-units   the lag, micro-units   what is left")
        rows_whole = []
        for name, M, pubs in (("ppμ", tb.M_P / tb.M_MU, (tb.SYSTEMS["ppμ"][2],)), ("ddμ", tb.M_D / tb.M_MU, (tb.SYSTEMS["ddμ"][2],)), ("ttμ", tb.M_T / tb.M_MU, (tb.SYSTEMS["ttμ"][2],)),
                                 ("H2+", tb.M_P, (tb.SYSTEMS["H2+"][2], -0.5871556792136)), ("D2+", tb.M_D, (D2_PUBLISHED, -0.5916031219032))):
            sc, Me = 1 / (1 + 0.5 / M), M + 0.5
            points = 28000
            hh = 14.0 / (points + 1)
            rr = hh * np.arange(1, points + 1)
            ev, vv = eigh_tridiagonal(1 / (Me / 2 * hh * hh) + U(rr) + BR(rr) / Me, np.full(points - 1, -0.5 / (Me / 2 * hh * hh)), select="i", select_range=(0, len(pubs) - 1))
            for lev, pub in enumerate(pubs):
                dv = np.diff(vv[:, lev])
                lag_e = -sc * 4 / Me ** 2 * float(np.sum(A_f(rr[:-1] + hh / 2) * dv * dv)) / (hh * hh)
                print(f"{name:6s}   v = {lev}   {sc * ev[lev]:+.10f}                                        {lag_e:+.10f}   {1e6 * (pub - sc * ev[lev]):+9.2f}                         {1e6 * lag_e:+9.2f}              {1e6 * (pub - sc * ev[lev] - lag_e):+8.2f}", flush=True)
                if whole:
                    rows_whole.append((name, lev, M, sc, Me, pub, sc * ev[lev], lag_e, vv[:, lev].copy(), rr, hh))
        if whole:
            C2_s, B_sp = CubicSpline(grid, lg[:, 3]), CubicSpline(grid, lg[:, 4])
            C2_f = lambda r: np.where(r > 12.0, lg[-1, 3], C2_s(np.clip(r, 0.3, 12.0)))
            B_f = lambda r: np.where(r > 12.0, lg[-1, 4], B_sp(np.clip(r, 0.3, 12.0)))
            print("H135, the whole second order:")
            print("R      c2(R)     of which the parting alone, the turning alone     b(R)")
            for R in (1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 6.0, 8.0, 10.0, 12.0):
                i_ = int(np.argmin(np.abs(grid - R)))
                print(f"{grid[i_]:5.2f}   {lg[i_, 3]:.4f}    {lg[i_, 5]:.4f}, {lg[i_, 6]:.4f}                                  {lg[i_, 4]:+.4f}", flush=True)
            print("checks at R = 2.0 with other steps (step in R, angle): a, c2, b   " + ";   ".join(f"({d_}, {t_}): {x_[0]:.4f}, {x_[3]:.4f}, {x_[4]:+.4f}" for d_, t_ in ((0.01, 0.02), (0.005, 0.02), (0.02, 0.02), (0.01, 0.01), (0.01, 0.04)) for x_ in (lag_a(2.0, d_, t_),)))
            print("system   level   what H134 left (micro-units)   the standing part   the mixed part   together   what is left now   the standing part's average of c2")
            for name, lev, M, sc, Me, pub, e_h133, lag_e, v_, rr, hh in rows_whole:
                stand = -sc / Me ** 2 * float(np.sum(C2_f(rr) * v_ * v_))
                mixed = -4 * sc / Me ** 2 * float(np.sum(B_f(rr[:-1] + hh / 2) * 0.5 * (v_[:-1] + v_[1:]) * np.diff(v_))) / hh
                left = pub - e_h133 - lag_e
                print(f"{name:6s}   v = {lev}   {1e6 * left:+9.2f}                    {1e6 * stand:+9.2f}           {1e6 * mixed:+8.2f}         {1e6 * (stand + mixed):+9.2f}   {1e6 * (left - stand - mixed):+8.2f}           {float(np.sum(C2_f(rr) * v_ * v_)):.4f}", flush=True)
            A2_s = CubicSpline(grid, lg[:, 7])
            A2_f = lambda r: np.where(r > 12.0, lg[-1, 7], A2_s(np.clip(r, 0.3, 12.0)))
            print("H136, the nuclei's energy in the lag's denominators (first correction):")
            print("a2(R) at R = 1, 2, 3, 4: " + ", ".join(f"{lg[int(np.argmin(np.abs(grid - R_))), 7]:.4f}" for R_ in (1.0, 2.0, 3.0, 4.0)) + "; a / a2 at R = 2 (the mean gap): " + f"{lg[int(np.argmin(np.abs(grid - 2.0))), 0] / lg[int(np.argmin(np.abs(grid - 2.0))), 7]:.3f}")
            print("system   level   the lag (micro-units)   its first correction   as a share of the lag   what H135 left with all three parts   left now   left now with the standing part but not the mixed")
            for name, lev, M, sc, Me, pub, e_h133, lag_e, v_, rr, hh in rows_whole:
                stand = -sc / Me ** 2 * float(np.sum(C2_f(rr) * v_ * v_))
                mixed = -4 * sc / Me ** 2 * float(np.sum(B_f(rr[:-1] + hh / 2) * 0.5 * (v_[:-1] + v_[1:]) * np.diff(v_))) / hh
                d1 = np.diff(v_) / hh
                d2_ = (v_[2:] - 2 * v_[1:-1] + v_[:-2]) / (hh * hh)
                eps = e_h133 / sc
                rm = rr[:-1] + hh / 2
                nc = 4 * sc / Me ** 2 * (float(np.sum(A2_f(rr[1:-1]) * d2_ * d2_)) / Me + float(np.sum(A2_f(rm) * (U(rm) + BR(rm) / Me - eps) * d1 * d1)))
                left3 = pub - e_h133 - lag_e - stand - mixed
                print(f"{name:6s}   v = {lev}   {1e6 * lag_e:+9.2f}               {1e6 * nc:+8.2f}               {-nc / lag_e:.3f}                    {1e6 * left3:+8.2f}                              {1e6 * (left3 - nc):+8.2f}   {1e6 * (left3 + mixed - nc):+8.2f}", flush=True)
            print("H137, a level foretold: T2+ (triton mass", tb.M_T, "electron masses)")
            for name, M in (("H2+", tb.M_P), ("D2+", tb.M_D), ("T2+", tb.M_T)):
                sc, Me = 1 / (1 + 0.5 / M), M + 0.5
                points = 28000
                hh = 14.0 / (points + 1)
                rr = hh * np.arange(1, points + 1)
                ev, vv = eigh_tridiagonal(1 / (Me / 2 * hh * hh) + U(rr) + BR(rr) / Me, np.full(points - 1, -0.5 / (Me / 2 * hh * hh)), select="i", select_range=(0, 1))
                for lev in (0, 1):
                    v_ = vv[:, lev]
                    d1 = np.diff(v_) / hh
                    d2_ = (v_[2:] - 2 * v_[1:-1] + v_[:-2]) / (hh * hh)
                    rm = rr[:-1] + hh / 2
                    lag_e = -sc * 4 / Me ** 2 * float(np.sum(A_f(rm) * d1 * d1))
                    stand = -sc / Me ** 2 * float(np.sum(C2_f(rr) * v_ * v_))
                    mixed = -4 * sc / Me ** 2 * float(np.sum(B_f(rm) * 0.5 * (v_[:-1] + v_[1:]) * d1))
                    nc = 4 * sc / Me ** 2 * (float(np.sum(A2_f(rr[1:-1]) * d2_ * d2_)) / Me + float(np.sum(A2_f(rm) * (U(rm) + BR(rm) / Me - ev[lev]) * d1 * d1)))
                    total = sc * ev[lev] + lag_e + stand + mixed + nc
                    shift = -0.91e-6 if lev == 0 else -1.00e-6
                    print(f"{name}   v = {lev}   computed by the whole chain {total:+.10f}   (lag {1e6 * lag_e:+.3f}, standing {1e6 * stand:+.3f}, mixed {1e6 * mixed:+.3f}, denominators {1e6 * nc:+.3f} micro-units)   foretold published value {total + shift:+.9f}", flush=True)
            ladder = (-0.599506910099, -0.593589927776, -0.587871233599, -0.582346606070, -0.577012172792, -0.571864401759, -0.566900094314, -0.562116379753, -0.557510711574,
                      -0.553080865383, -0.548824938502, -0.544741351321, -0.540828850479, -0.537086513973, -0.533513758329, -0.530110347998, -0.526876407157)
            M = tb.M_T
            sc, Me = 1 / (1 + 0.5 / M), M + 0.5
            lev_e = {}
            for points in (28000, 14000):
                hh = 14.0 / (points + 1)
                rr = hh * np.arange(1, points + 1)
                ev, vv = eigh_tridiagonal(1 / (Me / 2 * hh * hh) + U(rr) + BR(rr) / Me, np.full(points - 1, -0.5 / (Me / 2 * hh * hh)), select="i", select_range=(0, len(ladder) - 1))
                lev_e[points] = ev
                if points == 28000:
                    parts = []
                    rm = rr[:-1] + hh / 2
                    for lev in range(len(ladder)):
                        v_ = vv[:, lev]
                        d1 = np.diff(v_) / hh
                        d2_ = (v_[2:] - 2 * v_[1:-1] + v_[:-2]) / (hh * hh)
                        lag_e = -sc * 4 / Me ** 2 * float(np.sum(A_f(rm) * d1 * d1))
                        stand = -sc / Me ** 2 * float(np.sum(C2_f(rr) * v_ * v_))
                        mixed = -4 * sc / Me ** 2 * float(np.sum(B_f(rm) * 0.5 * (v_[:-1] + v_[1:]) * d1))
                        nc = 4 * sc / Me ** 2 * (float(np.sum(A2_f(rr[1:-1]) * d2_ * d2_)) / Me + float(np.sum(A2_f(rm) * (U(rm) + BR(rm) / Me - ev[lev]) * d1 * d1)))
                        parts.append((lag_e, stand + mixed + nc, float(np.sum(rr * v_ * v_)), float(rr[np.nonzero(np.abs(v_) > 0.01 * np.max(np.abs(v_)))[0][-1]])))
            t2_line = []
            print("the T2+ ladder, L = 0 (published: arXiv:2507.12243, tables I and III)")
            print("v   published   computed by the whole chain   published less computed (micro-units)   foretold   the lag   the other second-order parts   the grid's share taken out   mean R   reaches to R")
            for lev in range(len(ladder)):
                e_inf = (4 * lev_e[28000][lev] - lev_e[14000][lev]) / 3
                total = sc * e_inf + parts[lev][0] + parts[lev][1]
                fore = f"{-0.891 - 0.095 * lev:+.2f}" if lev <= 6 else "     "
                t2_line.append((ladder[lev], 1e6 * (ladder[lev] - total)))
                print(f"{lev:2d}   {ladder[lev]:+.12f}   {total:+.10f}   {1e6 * (ladder[lev] - total):+.3f}   {fore}   {1e6 * parts[lev][0]:+.3f}   {1e6 * parts[lev][1]:+.3f}   {1e6 * sc * (e_inf - lev_e[28000][lev]):+.4f}   {parts[lev][2]:.3f}   {parts[lev][3]:.2f}", flush=True)
            ladder_dt = (-0.599130662836, -0.592545017185, -0.586206019863, -0.580107895403, -0.574245408532, -0.568613850020, -0.563209025756, -0.558027249031, -0.553065336032,
                         -0.548320604633, -0.543790876563, -0.539474483152, -0.535370274852)
            M = 2 * tb.M_D * tb.M_T / (tb.M_D + tb.M_T)
            sc, Me = 1 / (1 + 0.5 / M), M + 0.5
            lev_e = {}
            for points in (28000, 14000):
                hh = 14.0 / (points + 1)
                rr = hh * np.arange(1, points + 1)
                ev, vv = eigh_tridiagonal(1 / (Me / 2 * hh * hh) + U(rr) + BR(rr) / Me, np.full(points - 1, -0.5 / (Me / 2 * hh * hh)), select="i", select_range=(0, len(ladder_dt) - 1))
                lev_e[points] = ev
                if points == 28000:
                    parts = []
                    rm = rr[:-1] + hh / 2
                    for lev in range(len(ladder_dt)):
                        v_ = vv[:, lev]
                        d1 = np.diff(v_) / hh
                        d2_ = (v_[2:] - 2 * v_[1:-1] + v_[:-2]) / (hh * hh)
                        lag_e = -sc * 4 / Me ** 2 * float(np.sum(A_f(rm) * d1 * d1))
                        stand = -sc / Me ** 2 * float(np.sum(C2_f(rr) * v_ * v_))
                        mixed = -4 * sc / Me ** 2 * float(np.sum(B_f(rm) * 0.5 * (v_[:-1] + v_[1:]) * d1))
                        nc = 4 * sc / Me ** 2 * (float(np.sum(A2_f(rr[1:-1]) * d2_ * d2_)) / Me + float(np.sum(A2_f(rm) * (U(rm) + BR(rm) / Me - ev[lev]) * d1 * d1)))
                        unl_ = -sc ** 3 / 8 * (1 / tb.M_D - 1 / tb.M_T) ** 2 * float(np.sum(d1 * d1))
                        parts.append((lag_e, stand + mixed + nc, unl_))
            xs = np.array([x_ for x_, _ in t2_line])
            ys = np.array([y_ for _, y_ in t2_line])
            print(f"H138, unequal nuclei: DT+ (deuteron {tb.M_D}, triton {tb.M_T}; like nuclei of mass 2 mu = {M:.4f}), L = 0 (published: arXiv:2507.12243, tables I and II)")
            print("v   published   computed (chain with 2 mu, and the unlike term)   the unlike term (micro-units)   published less computed   the T2+ line at this energy   off the line   off the line without the unlike term")
            for lev in range(len(ladder_dt)):
                e_inf = (4 * lev_e[28000][lev] - lev_e[14000][lev]) / 3
                total = sc * e_inf + parts[lev][0] + parts[lev][1] + parts[lev][2]
                rem = 1e6 * (ladder_dt[lev] - total)
                line = float(np.interp(ladder_dt[lev], xs, ys))
                print(f"{lev:2d}   {ladder_dt[lev]:+.12f}   {total:+.10f}   {1e6 * parts[lev][2]:+.4f}   {rem:+.3f}   {line:+.3f}   {rem - line:+.3f}   {rem + 1e6 * parts[lev][2] - line:+.3f}", flush=True)
            M = 2 * tb.M_P * tb.M_D / (tb.M_P + tb.M_D)
            sc, Me = 1 / (1 + 0.5 / M), M + 0.5
            lev_e = {}
            for points in (28000, 14000):
                hh = 14.0 / (points + 1)
                rr = hh * np.arange(1, points + 1)
                ev, vv = eigh_tridiagonal(1 / (Me / 2 * hh * hh) + U(rr) + BR(rr) / Me, np.full(points - 1, -0.5 / (Me / 2 * hh * hh)), select="i", select_range=(0, 4))
                lev_e[points] = ev
                if points == 28000:
                    parts = []
                    rm = rr[:-1] + hh / 2
                    for lev in range(5):
                        v_ = vv[:, lev]
                        d1 = np.diff(v_) / hh
                        d2_ = (v_[2:] - 2 * v_[1:-1] + v_[:-2]) / (hh * hh)
                        lag_e = -sc * 4 / Me ** 2 * float(np.sum(A_f(rm) * d1 * d1))
                        stand = -sc / Me ** 2 * float(np.sum(C2_f(rr) * v_ * v_))
                        mixed = -4 * sc / Me ** 2 * float(np.sum(B_f(rm) * 0.5 * (v_[:-1] + v_[1:]) * d1))
                        nc = 4 * sc / Me ** 2 * (float(np.sum(A2_f(rr[1:-1]) * d2_ * d2_)) / Me + float(np.sum(A2_f(rm) * (U(rm) + BR(rm) / Me - ev[lev]) * d1 * d1)))
                        unl_ = -sc ** 3 / 8 * (1 / tb.M_P - 1 / tb.M_D) ** 2 * float(np.sum(d1 * d1))
                        parts.append((lag_e, stand + mixed + nc, unl_))
            print(f"HD+ foretold (proton {tb.M_P}, deuteron {tb.M_D}; 2 mu = {M:.4f}), L = 0")
            print("v   computed (chain with 2 mu, and the unlike term)   the unlike term (micro-units)   the T2+ line at this energy   foretold published value")
            for lev in range(5):
                e_inf = (4 * lev_e[28000][lev] - lev_e[14000][lev]) / 3
                total = sc * e_inf + parts[lev][0] + parts[lev][1] + parts[lev][2]
                line = float(np.interp(total, xs, ys))
                print(f"{lev:2d}   {total:+.10f}   {1e6 * parts[lev][2]:+.4f}   {line:+.3f}   {total + 1e-6 * line:+.10f}", flush=True)
            if unlike:
                def unlike_parts(R, d=0.01, th=0.02, dz=0.01):
                    a, A = basis(R)
                    pp = a[:, None] + a[None]
                    mu = a[:, None] * a[None] / pp
                    dd = np.sum((A[:, None, :] - A[None]) ** 2, axis=2)
                    S = (np.pi / pp) ** 1.5 * np.exp(-mu * dd)
                    T = mu * (3 - 2 * mu * dd) * S
                    Pm = (a[:, None, None] * A[:, None, :] + a[None, :, None] * A[None]) / pp[:, :, None]
                    V = 0.0
                    for zc in (-R / 2, R / 2):
                        V = V - 2 * np.pi / pp * np.exp(-mu * dd) * F0(pp * np.sum((Pm - np.array([0.0, 0.0, zc])) ** 2, axis=2))
                    s_, Uu = np.linalg.eigh(S)
                    keep = s_ > cut * s_.max()
                    nmin = None
                    if same_count == "count":                         # as in H142: one count kept across the difference in R
                        nmin = min(int(keep.sum()), solve(R - d)[3], solve(R + d)[3])
                        keep = np.arange(len(s_)) >= len(s_) - nmin
                    X = Uu[:, keep] / np.sqrt(s_[keep])
                    Xf = X if same_count is True else None
                    e, Cc = np.linalg.eigh(X.T @ (T + V) @ X)
                    Cn = X @ Cc
                    _, _, c0, _ = solve(R, nmin, Xf)
                    _, _, cm, _ = solve(R - d, nmin, Xf)
                    _, _, cp, _ = solve(R + d, nmin, Xf)
                    g = lambda R_, th_, dx_, dz_, c_: Cn.T @ overlap(a, A, *((lambda ab: (ab[0], ab[1] + np.array([dx_, 0.0, dz_])))(basis(R_, th_)))) @ c_
                    p_n = -(g(R, 0.0, 0.0, dz, c0) - g(R, 0.0, 0.0, -dz, c0)) / (2 * dz)
                    rz = -(g(R + d, 0.0, 0.0, dz, cp) - g(R + d, 0.0, 0.0, -dz, cp) - g(R - d, 0.0, 0.0, dz, cm) + g(R - d, 0.0, 0.0, -dz, cm)) / (4 * d * dz)
                    tx = -(g(R, th, dz, 0.0, c0) - g(R, th, -dz, 0.0, c0) - g(R, -th, dz, 0.0, c0) + g(R, -th, -dz, 0.0, c0)) / (4 * th * dz)
                    s_n = rz + 2 * tx / R - p_n / R
                    gap = e[1:] - e[0]
                    return (float(np.sum(p_n[1:] ** 2 / gap)), float(np.sum(s_n[1:] ** 2 / gap)), float(np.sum(s_n[1:] * p_n[1:] / gap)),
                            float(np.sum(rz[1:] ** 2 / gap)), float(np.sum((2 * tx[1:] / R) ** 2 / gap)), float(np.sum((p_n[1:] / R) ** 2 / gap)),
                            float(np.sum(p_n[1:] ** 2 / gap ** 2)), float(abs(s_n[1]) / gap[0]), float(gap[0]), float(s_n[1] ** 2 / gap[0]),
                            float(abs(p_n[1])), float(s_n[1] * np.sign(p_n[1]))) + (lambda od: (float(od[0]), float(s_n[1 + od[1]] ** 2 / gap[od[1]]), float(gap[od[1]]), float(p_n[1 + od[1]] ** 2 / gap[od[1]]), float(len(od))))(
                                np.nonzero((np.abs(p_n[1:]) > 1e-5) | (np.abs(s_n[1:]) > 1e-5))[0])   # the odd states by their amplitudes; the second of them (first look for a third curve)
                print("H139, the standing part of the unlike term:")
                print("checks at R = 2.0 (steps in R, angle, shift): sum p^2/gap (1/2 by the sum rule), c', b'   " + ";   ".join(f"({d_}, {t_}, {z_}): {x_[0]:.4f}, {x_[1]:.4f}, {x_[2]:+.4f}" for d_, t_, z_ in ((0.01, 0.02, 0.01), (0.005, 0.02, 0.01), (0.01, 0.01, 0.01), (0.01, 0.02, 0.005), (0.02, 0.04, 0.02)) for x_ in (unlike_parts(2.0, d_, t_, z_),)), flush=True)
                ug = grid[grid <= max(7.05, far + 0.05)]
                ru = float(ug[-1])
                ul = np.array([unlike_parts(R) for R in ug])
                print("R      sum p^2/gap   c'(R)     b'(R)     parting alone   turning alone   the 1/R part alone")
                for R in (0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0, 7.0):
                    i_ = int(np.argmin(np.abs(ug - R)))
                    print(f"{ug[i_]:5.2f}   {ul[i_, 0]:.4f}        {ul[i_, 1]:.4f}    {ul[i_, 2]:+.4f}   {ul[i_, 3]:.4f}          {ul[i_, 4]:.4f}          {ul[i_, 5]:.4f}", flush=True)
                Cu_s = CubicSpline(ug, ul[:, 1])
                Bu_s = CubicSpline(ug, ul[:, 2])
                Pu_s = CubicSpline(ug, ul[:, 0])
                Cu_f = lambda r: np.where(r > ru, ul[-1, 1], Cu_s(np.clip(r, 0.3, ru)))
                Bu_f = lambda r: np.where(r > ru, ul[-1, 2], Bu_s(np.clip(r, 0.3, ru)))
                Pu_f = lambda r: np.where(r > ru, ul[-1, 0], Pu_s(np.clip(r, 0.3, ru)))
                hd_pub = (-0.59789796860903, -0.58918182955696, -0.58090370021837, -0.57305054655187, -0.56561104207681)
                print("ion   v   the moving part by the sum rule (H138)   the same with our own sum   the standing part   the mixed part   standing and mixed   off the T2+ line before (H138)   off the line with them")
                for name, M1, M2, pubs in (("HD+", tb.M_P, tb.M_D, hd_pub), ("DT+", tb.M_D, tb.M_T, ladder_dt)):
                    M = 2 * M1 * M2 / (M1 + M2)
                    sc, Me = 1 / (1 + 0.5 / M), M + 0.5
                    kap2 = (sc * (1 / M1 - 1 / M2) / 2) ** 2                # kappa is scaled as the like terms are (H147)
                    lev_e = {}
                    for points in (28000, 14000):
                        hh = 14.0 / (points + 1)
                        rr = hh * np.arange(1, points + 1)
                        ev, vv = eigh_tridiagonal(1 / (Me / 2 * hh * hh) + U(rr) + BR(rr) / Me, np.full(points - 1, -0.5 / (Me / 2 * hh * hh)), select="i", select_range=(0, len(pubs) - 1))
                        lev_e[points] = ev
                        if points == 28000:
                            keepv = vv.copy()
                            rm = rr[:-1] + hh / 2
                            rr_f, hh_f = rr.copy(), hh
                    for lev in range(len(pubs)):
                        v_ = keepv[:, lev]
                        d1 = np.diff(v_) / hh_f
                        d2_ = (v_[2:] - 2 * v_[1:-1] + v_[:-2]) / (hh_f * hh_f)
                        vm = 0.5 * (v_[:-1] + v_[1:])
                        lag_e = -sc * 4 / Me ** 2 * float(np.sum(A_f(rm) * d1 * d1))
                        stand = -sc / Me ** 2 * float(np.sum(C2_f(rr_f) * v_ * v_))
                        mixed = -4 * sc / Me ** 2 * float(np.sum(B_f(rm) * vm * d1))
                        nc = 4 * sc / Me ** 2 * (float(np.sum(A2_f(rr_f[1:-1]) * d2_ * d2_)) / Me + float(np.sum(A2_f(rm) * (U(rm) + BR(rm) / Me - lev_e[28000][lev]) * d1 * d1)))
                        mov = -sc * kap2 * 0.5 * float(np.sum(d1 * d1))
                        mov_own = -sc * kap2 * float(np.sum(Pu_f(rm) * d1 * d1))
                        st_u = -sc * kap2 * float(np.sum(Cu_f(rr_f) * v_ * v_))
                        mx_u = -sc * kap2 * 2 * float(np.sum(Bu_f(rm) * vm * d1))
                        e_inf = (4 * lev_e[28000][lev] - lev_e[14000][lev]) / 3
                        total = sc * e_inf + lag_e + stand + mixed + nc + mov
                        off = 1e6 * (pubs[lev] - total) - float(np.interp(pubs[lev], xs, ys))
                        print(f"{name}   {lev:2d}   {1e6 * mov:+.4f}   {1e6 * mov_own:+.4f}   {1e6 * st_u:+.4f}   {1e6 * mx_u:+.4f}   {1e6 * (st_u + mx_u):+.4f}   {off:+.4f}   {off - 1e6 * (st_u + mx_u):+.4f}", flush=True)
                line_s = CubicSpline(xs, ys)
                A2u_s = CubicSpline(ug, ul[:, 6])
                A2u_f = lambda r: np.where(r > ru, ul[-1, 6], A2u_s(np.clip(r, 0.3, ru)))
                print("a2u(R) = sum p^2 / gap^2 at R = 1, 2, 3, 4, 5: " + ", ".join(f"{ul[int(np.argmin(np.abs(ug - R_))), 6]:.3f}" for R_ in (1.0, 2.0, 3.0, 4.0, 5.0)))
                MP_, MD_ = 1836.15267261, 3670.4829652
                h2_pub = (-0.59713906307939, -0.58715567909619, -0.57775190441508, -0.56890849873086, -0.56060922084967, -0.55284074989655, -0.54559265099383, -0.53885738696741, -0.53263037935627, -0.52691012401632)
                d2_pub = (-0.59878878430446, -0.59160312183123, -0.58471220689608, -0.57810859128475, -0.57178559846103, -0.56573730273464, -0.55995851397872, -0.55444476787707, -0.54919232177366,
                          -0.54419815629512, -0.53945998302535, -0.53497625863293, -0.53074620598953)
                hd_pub2 = hd_pub + (-0.55857552082556, -0.55193594895682, -0.54568591529293, -0.53982064154582, -0.53433701356127, -0.52923363556611)
                print("H140, the ladders against the T2+ line (published: arXiv:quant-ph/0701139, J = 0; the line as a smooth curve)")
                print("ion   v   published   computed, all parts   published less computed (micro-units)   the line   off the line   the unlike parts together   reaches to R")
                for name, M1, M2, pubs in (("H2+", MP_, MP_, h2_pub), ("D2+", MD_, MD_, d2_pub), ("HD+", MP_, MD_, hd_pub2)):
                    M = 2 * M1 * M2 / (M1 + M2)
                    sc, Me = 1 / (1 + 0.5 / M), M + 0.5
                    kap2 = (sc * (1 / M1 - 1 / M2) / 2) ** 2                # kappa is scaled as the like terms are (H147)
                    lev_e = {}
                    for points in (28000, 14000):
                        hh = 14.0 / (points + 1)
                        rr = hh * np.arange(1, points + 1)
                        ev, vv = eigh_tridiagonal(1 / (Me / 2 * hh * hh) + U(rr) + BR(rr) / Me, np.full(points - 1, -0.5 / (Me / 2 * hh * hh)), select="i", select_range=(0, len(pubs) - 1))
                        lev_e[points] = ev
                        if points == 28000:
                            keepv = vv.copy()
                            rm = rr[:-1] + hh / 2
                            rr_f, hh_f = rr.copy(), hh
                    offs = []
                    for lev in range(len(pubs)):
                        v_ = keepv[:, lev]
                        d1 = np.diff(v_) / hh_f
                        d2_ = (v_[2:] - 2 * v_[1:-1] + v_[:-2]) / (hh_f * hh_f)
                        vm = 0.5 * (v_[:-1] + v_[1:])
                        lag_e = -sc * 4 / Me ** 2 * float(np.sum(A_f(rm) * d1 * d1))
                        stand = -sc / Me ** 2 * float(np.sum(C2_f(rr_f) * v_ * v_))
                        mixed = -4 * sc / Me ** 2 * float(np.sum(B_f(rm) * vm * d1))
                        nc = 4 * sc / Me ** 2 * (float(np.sum(A2_f(rr_f[1:-1]) * d2_ * d2_)) / Me + float(np.sum(A2_f(rm) * (U(rm) + BR(rm) / Me - lev_e[28000][lev]) * d1 * d1)))
                        un = -sc * kap2 * (0.5 * float(np.sum(d1 * d1)) + float(np.sum(Cu_f(rr_f) * v_ * v_)) + 2 * float(np.sum(Bu_f(rm) * vm * d1)))
                        e_inf = (4 * lev_e[28000][lev] - lev_e[14000][lev]) / 3
                        total = sc * e_inf + lag_e + stand + mixed + nc + un
                        rem = 1e6 * (pubs[lev] - total)
                        line = float(line_s(pubs[lev]))
                        offs.append(rem - line)
                        reach = float(rr_f[np.nonzero(np.abs(v_) > 0.01 * np.max(np.abs(v_)))[0][-1]])
                        ncu = sc * kap2 * (float(np.sum(A2u_f(rr_f[1:-1]) * d2_ * d2_)) / Me + float(np.sum(A2u_f(rm) * (U(rm) + BR(rm) / Me - lev_e[28000][lev]) * d1 * d1)))
                        print(f"{name}   {lev:2d}   {pubs[lev]:+.14f}   {total:+.10f}   {rem:+.4f}   {line:+.4f}   {rem - line:+.4f}   {1e6 * un:+.4f}   {reach:.2f}   H141: the unlike denominators' first correction {1e6 * ncu:+.4f}, off the line with it {rem - line - 1e6 * ncu:+.4f}", flush=True)
                    print(f"{name}: mean off the line {np.mean(offs):+.4f}, smallest {min(offs):+.4f}, largest {max(offs):+.4f}, scatter about the mean (root mean square) {np.std(offs):.4f}")
                nk_ = vals[:, 4].astype(int)
                ch_ = np.nonzero(np.diff(nk_))[0]
                print(f"the curve: limit for dropping {cut:g}; computed every {step} in R up to {far}; Gaussians kept: {nk_.min()} to {nk_.max()}, the count changes {len(ch_)} times along the grid" + (", between R = " + ", ".join(f"{grid[i_]:.2f} and {grid[i_ + 1]:.2f}" for i_ in ch_[:12]) if len(ch_) else ""))
                if high:
                    t2_hi = ladder + (-0.523812434177, -0.520919318989, -0.518198363694, -0.515651306711, -0.513280350788, -0.511088195104, -0.509078071361, -0.507253783115, -0.505619745859,
                                      -0.504181021276, -0.502943328831, -0.501912989749, -0.501096673070)
                    hd_hi = hd_pub2 + (-0.52451091017174, -0.52017114777622, -0.51621870996171, -0.51266019225270, -0.50950465133511, -0.50676387781730, -0.50445269886425, -0.50258923378925,
                                       -0.50119479911831)
                    def chain_levels(M1, M2, n):
                        M = 2 * M1 * M2 / (M1 + M2)
                        sc, Me = 1 / (1 + 0.5 / M), M + 0.5
                        kap2 = (sc * (1 / M1 - 1 / M2) / 2) ** 2            # kappa is scaled as the like terms are (H147)
                        lev_e = {}
                        for points in (56000, 28000):
                            hh = 28.0 / (points + 1)
                            rr = hh * np.arange(1, points + 1)
                            ev, vv = eigh_tridiagonal(1 / (Me / 2 * hh * hh) + U(rr) + BR(rr) / Me, np.full(points - 1, -0.5 / (Me / 2 * hh * hh)), select="i", select_range=(0, n - 1))
                            lev_e[points] = ev
                            if points == 56000:
                                keepv, rr_f, hh_f = vv.copy(), rr.copy(), hh
                        rm = rr_f[:-1] + hh_f / 2
                        out = []
                        for lev in range(n):
                            v_ = keepv[:, lev]
                            d1 = np.diff(v_) / hh_f
                            d2_ = (v_[2:] - 2 * v_[1:-1] + v_[:-2]) / (hh_f * hh_f)
                            vm = 0.5 * (v_[:-1] + v_[1:])
                            like = (-sc * 4 / Me ** 2 * float(np.sum(A_f(rm) * d1 * d1)) - sc / Me ** 2 * float(np.sum(C2_f(rr_f) * v_ * v_)) - 4 * sc / Me ** 2 * float(np.sum(B_f(rm) * vm * d1))
                                    + 4 * sc / Me ** 2 * (float(np.sum(A2_f(rr_f[1:-1]) * d2_ * d2_)) / Me + float(np.sum(A2_f(rm) * (U(rm) + BR(rm) / Me - lev_e[56000][lev]) * d1 * d1))))
                            mov = -sc * kap2 * 0.5 * float(np.sum(d1 * d1))
                            st = -sc * kap2 * (float(np.sum(Cu_f(rr_f) * v_ * v_)) + 2 * float(np.sum(Bu_f(rm) * vm * d1)))
                            e_inf = (4 * lev_e[56000][lev] - lev_e[28000][lev]) / 3
                            reach = float(rr_f[np.nonzero(np.abs(v_) > 0.01 * np.max(np.abs(v_)))[0][-1]])
                            den = sc * kap2 / Me * float(np.sum(G1_s(np.clip(rr_f, 0.3, ru), 1) ** 2 * (rr_f <= ru) * v_ * v_))
                            ncu = sc * kap2 * (float(np.sum(A2u_f(rr_f[1:-1]) * d2_ * d2_)) / Me + float(np.sum(A2u_f(rm) * (U(rm) + BR(rm) / Me - lev_e[56000][lev]) * d1 * d1)))
                            out.append((sc * e_inf + like, mov, st, reach, den, ncu))
                        return out
                    G1_s = CubicSpline(ug, ul[:, 7])
                    print("H143, HD+ up the ladder (T2+ line from 30 levels; curve computed finely out to R = " + f"{far})")
                    t2c = chain_levels(tb.M_T, tb.M_T, len(t2_hi))
                    rem_t2 = np.array([1e6 * (t2_hi[k] - t2c[k][0]) for k in range(len(t2_hi))])
                    print("T2+ published less computed, v = 0 to 29: " + " ".join(f"{x_:+.3f}" for x_ in rem_t2) + f"; the top level reaches R = {t2c[-1][3]:.1f}")
                    line_hi = CubicSpline(np.array(t2_hi), rem_t2)
                    hdc = chain_levels(MP_, MD_, len(hd_hi))
                    print("HD+ v   published   the moving part   the standing and mixed parts   published less computed   the line   off the line   off the line without the standing and mixed parts   reaches to R   c' there")
                    for k in range(len(hd_hi)):
                        tot = hdc[k][0] + hdc[k][1] + hdc[k][2]
                        rem = 1e6 * (hd_hi[k] - tot)
                        ln_ = float(line_hi(hd_hi[k]))
                        print(f"{k:2d}   {hd_hi[k]:+.14f}   {1e6 * hdc[k][1]:+.4f}   {1e6 * hdc[k][2]:+.4f}   {rem:+.4f}   {ln_:+.4f}   {rem - ln_:+.4f}   {rem - ln_ + 1e6 * hdc[k][2]:+.4f}   {hdc[k][3]:.2f}   {float(Cu_f(np.array(min(hdc[k][3], ru)))):.1f}", flush=True)
                    print("H144, the nuclei's energy in the standing part's denominator (the lowest odd state alone), first correction:")
                    print("R: gap to the odd state, its share of c', |s_1| / gap:   " + ";   ".join(f"{ug[i_]:.1f}: {ul[i_, 8]:.5f}, {ul[i_, 9] / ul[i_, 1]:.3f}, {ul[i_, 7]:.2f}" for R_ in (2.0, 4.0, 6.0, 7.0, 8.0, 9.0, 10.0, 11.0, 12.0) for i_ in (int(np.argmin(np.abs(ug - R_))),)))
                    print("HD+ v   the standing and mixed parts   the correction   as a share   off the line before   off the line with it")
                    for k in range(len(hd_hi)):
                        tot = hdc[k][0] + hdc[k][1] + hdc[k][2]
                        off = 1e6 * (hd_hi[k] - tot) - float(line_hi(hd_hi[k]))
                        print(f"{k:2d}   {1e6 * hdc[k][2]:+.4f}   {1e6 * hdc[k][4]:+.4f}   {-hdc[k][4] / hdc[k][2]:.3f}   {off:+.4f}   {off - 1e6 * hdc[k][4]:+.4f}", flush=True)
                    print("H145, the muonic ions with unlike nuclei, foretold (energies in the muon's units; micro-units for the parts)")
                    mu_ = tb.M_MU
                    rem_like = {}
                    for name, M1, M2 in (("ppμ", tb.M_P, tb.M_P), ("ddμ", tb.M_D, tb.M_D), ("ttμ", tb.M_T, tb.M_T)):
                        c_ = chain_levels(M1 / mu_, M2 / mu_, 1)[0]
                        rem_like[name] = (2 * (M1 / mu_) * (M2 / mu_) / (M1 / mu_ + M2 / mu_), 1e6 * (tb.SYSTEMS[name][2] - c_[0]))
                        print(f"{name}: like nuclei of mass {rem_like[name][0]:.4f}; computed {c_[0]:+.10f}, published {tb.SYSTEMS[name][2]:+.11f}, left {rem_like[name][1]:+.2f}", flush=True)
                    def like_left(M):
                        (ma, ra), (mb, rb) = (rem_like["ppμ"], rem_like["ddμ"]) if M < rem_like["ddμ"][0] else (rem_like["ddμ"], rem_like["ttμ"])
                        return ra * (M / ma) ** (np.log(rb / ra) / np.log(mb / ma))
                    print("ion   2 mu   kappa^2   computed as like nuclei of mass 2 mu   the moving part   its denominators' correction   the standing and mixed parts   the lowest odd state's denominator   computed with all   what like nuclei of that mass are left with   foretold published value")
                    for name, M1, M2 in (("pdμ", tb.M_P, tb.M_D), ("ptμ", tb.M_P, tb.M_T), ("dtμ", tb.M_D, tb.M_T)):
                        c_ = chain_levels(M1 / mu_, M2 / mu_, 1)[0]
                        M = 2 * (M1 / mu_) * (M2 / mu_) / (M1 / mu_ + M2 / mu_)
                        tot = c_[0] + c_[1] + c_[5] + c_[2] + c_[4]
                        print(f"{name}   {M:.4f}   {((mu_ / M1 - mu_ / M2) / 2) ** 2:.3e} (unscaled)   {c_[0]:+.10f}   {1e6 * c_[1]:+.2f}   {1e6 * c_[5]:+.2f}   {1e6 * c_[2]:+.2f}   {1e6 * c_[4]:+.2f}   {tot:+.10f}   {like_left(M):+.2f}   {tot + 1e-6 * like_left(M):+.9f}", flush=True)
                    from scipy.sparse import diags as sp_diags, bmat as sp_bmat
                    from scipy.sparse.linalg import eigsh
                    G1g_s, P1_s, S1_s = CubicSpline(ug, ul[:, 8]), CubicSpline(ug, ul[:, 10]), CubicSpline(ug, ul[:, 11])
                    hold = lambda sp_, r: np.where(r > ru, float(sp_(ru)), sp_(np.clip(r, 0.3, ru)))
                    def bracket_odd(R, d=0.01, th=0.01):                  # <-grad_R^2> for the lowest odd cloud, as `bracket` does for the even one
                        _, _, c, _ = solve(R, state=1)
                        _, _, cm, _ = solve(R - d, state=1)
                        _, _, cp, _ = solve(R + d, state=1)
                        am, Am = basis(R - d); ap, Ap = basis(R + d)
                        radial = (1 - cm @ overlap(am, Am, ap, Ap) @ cp) / (2 * d * d)
                        a0, A0 = basis(R); at, At = basis(R, th)
                        turn = 2 * (1 - c @ overlap(a0, A0, at, At) @ c) / th ** 2
                        return radial + 2 * turn / R ** 2, radial, 2 * turn / R ** 2
                    bo = np.array([bracket_odd(R) for R in ug])
                    BRu_s = CubicSpline(ug, bo[:, 0])
                    def two_curves(M1, M2, n_pts=8000, rmax=24.0, lev=0, odd_own=False, shift=None):
                        M = 2 * M1 * M2 / (M1 + M2)
                        sc, Me = 1 / (1 + 0.5 / M), M + 0.5
                        kap = sc * (1 / M1 - 1 / M2) / 2                    # kappa is scaled as the like terms are (H147)
                        hh = rmax / (n_pts + 1)
                        rr = hh * np.arange(1, n_pts + 1)
                        dg = 1 / (Me / 2 * hh * hh) + U(rr) + BR(rr) / Me
                        od = np.full(n_pts - 1, -0.5 / (Me / 2 * hh * hh))
                        gp = np.maximum(hold(G1g_s, rr), 1e-6)
                        pp_, ss_ = hold(P1_s, rr), hold(S1_s, rr)
                        ev, vv = eigh_tridiagonal(dg, od, select="i", select_range=(lev, lev))
                        v_ = vv[:, 0]
                        Dm = sp_diags([np.full(n_pts - 1, 0.5 / hh), np.full(n_pts - 1, -0.5 / hh)], [1, -1])
                        C = sp_diags(pp_) @ Dm + sp_diags(ss_)
                        Hg = sp_diags([dg, od, od], [0, 1, -1])
                        Hu = sp_diags([dg + gp + ((hold(BRu_s, rr) - BR(rr)) / Me if odd_own else 0.0), od, od], [0, 1, -1])
                        H = sp_bmat([[Hg, kap * C.T], [kap * C, Hu]]).tocsc()
                        ec, wc = eigsh(H, k=1, sigma=float(ev[0]) - (shift if shift is not None else (0.01 if lev == 0 else 1e-6)), which="LM")
                        dv = Dm @ v_
                        first = -kap ** 2 * float(np.sum((pp_ * dv + ss_ * v_) ** 2 / gp))                      # second order, the lowest odd state alone
                        rest = -kap ** 2 * (float(np.sum((Cu_f(rr) - ss_ ** 2 / gp) * v_ * v_)) + 2 * float(np.sum((Bu_f(rr) - ss_ * pp_ / gp) * v_ * dv))
                                            + float(np.sum((0.5 - pp_ ** 2 / gp) * dv * dv)))                   # the other odd states, second order
                        a2r = hold(A2u_f, rr) - pp_ ** 2 / gp ** 2              # sum of p_n^2 / gap_n^2 over the other odd states (H149)
                        d2v = np.zeros(n_pts)
                        d2v[1:-1] = (v_[2:] - 2 * v_[1:-1] + v_[:-2]) / (hh * hh)
                        rest_mov = -kap ** 2 * float(np.sum((0.5 - pp_ ** 2 / gp) * dv * dv))
                        rest_den = kap ** 2 * (float(np.sum(a2r * d2v * d2v)) / Me + float(np.sum(a2r * (U(rr) + BR(rr) / Me - float(ev[0])) * dv * dv)))
                        return sc * (float(ec[0]) - float(ev[0])), sc * first, sc * rest, float(np.sum(wc[n_pts:, 0] ** 2)), sc * rest_mov, sc * rest_den, float(np.min(a2r[rr < 8.0]))
                    print("H146, the even and the odd curve solved together (micro-units)")
                    print("ion   the two curves together less the even one alone   the same by the second order (lowest odd state)   the other odd states (second order)   the whole unlike effect so computed   the odd curve's share of the state   the true effect")
                    chk = two_curves(MP_, MD_)
                    print(f"HD+ v = 0 (the check)   {1e6 * chk[0]:+.4f}   {1e6 * chk[1]:+.4f}   {1e6 * chk[2]:+.4f}   {1e6 * (chk[0] + chk[2]):+.4f}   {chk[3]:.2e}   (H139, H141: moving -0.0510, standing and mixed -0.0269, denominators +0.0010: together -0.0769)", flush=True)
                    for name, M1, M2, true_ in (("pdμ", tb.M_P, tb.M_D, -1221.4), ("ptμ", tb.M_P, tb.M_T, -2199.7), ("dtμ", tb.M_D, tb.M_T, -143.9)):
                        for n_pts in (8000, 16000):
                            c_ = two_curves(M1 / mu_, M2 / mu_, n_pts=n_pts)
                            print(f"{name} ({n_pts} points)   {1e6 * c_[0]:+.2f}   {1e6 * c_[1]:+.2f}   {1e6 * c_[2]:+.2f}   {1e6 * (c_[0] + c_[2]):+.2f}   {c_[3]:.4f}   {true_:+.1f}   ratio {(c_[0] + c_[2]) * 1e6 / true_:.3f}", flush=True)
                    print("H147, the odd curve's own first-order term:")
                    print("R: <-grad_R^2> of the even cloud, of the odd cloud (parting, turning):   " + ";   ".join(f"{ug[i_]:.1f}: {float(BR(np.array(ug[i_]))):.4f}, {bo[i_, 0]:.4f} ({bo[i_, 1]:.4f}, {bo[i_, 2]:.4f})" for R_ in (1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0, 12.0) for i_ in (int(np.argmin(np.abs(ug - R_))),)))
                    chk = two_curves(MP_, MD_, odd_own=True)
                    print(f"HD+ v = 0   the two curves together {1e6 * chk[0]:+.4f}, with the other odd states {1e6 * (chk[0] + chk[2]):+.4f}")
                    for name, M1, M2, true_ in (("pdμ", tb.M_P, tb.M_D, -1221.4), ("ptμ", tb.M_P, tb.M_T, -2199.7), ("dtμ", tb.M_D, tb.M_T, -143.9)):
                        c_ = two_curves(M1 / mu_, M2 / mu_, odd_own=True)
                        print(f"{name}   the two curves together {1e6 * c_[0]:+.2f}   the other odd states {1e6 * c_[2]:+.2f}   the whole {1e6 * (c_[0] + c_[2]):+.2f}   the true effect {true_:+.1f}   ratio {(c_[0] + c_[2]) * 1e6 / true_:.3f}   the odd curve's share {c_[3]:.4f}", flush=True)
                    print("H148, the two curves together up the HD+ ladder (micro-units)")
                    print("v   the two curves together   its second order   the other odd states   the whole   the count of H143 (moving, standing and mixed)   off the line by the count   off the line by the two curves   the odd curve's share")
                    for k in range(len(hd_hi)):
                        c_ = two_curves(MP_, MD_, lev=k, odd_own=True)
                        base = 1e6 * (hd_hi[k] - hdc[k][0]) - float(line_hi(hd_hi[k]))
                        print(f"{k:2d}   {1e6 * c_[0]:+.4f}   {1e6 * c_[1]:+.4f}   {1e6 * c_[2]:+.4f}   {1e6 * (c_[0] + c_[2]):+.4f}   {1e6 * (hdc[k][1] + hdc[k][2]):+.4f}   {base - 1e6 * (hdc[k][1] + hdc[k][2]):+.4f}   {base - 1e6 * (c_[0] + c_[2]):+.4f}   {c_[3]:.2e}", flush=True)
                    print("H148, other settings (foretold: none moves a level by more than 0.0005 micro-units)")
                    print("v   the whole unlike effect: as above (8000 points to R = 24, shift 1e-6)   16000 points   to R = 32 with 10667 points   shift 3e-6")
                    for k in (0, 5, 10, 15, 17, 18, 19):
                        vals = [two_curves(MP_, MD_, lev=k, odd_own=True, **kw) for kw in ({}, {"n_pts": 16000}, {"n_pts": 10667, "rmax": 32.0}, {"shift": 3e-6})]
                        print(f"{k:2d}   " + "   ".join(f"{1e6 * (v_[0] + v_[2]):+.5f}" for v_ in vals), flush=True)
                    print("H149, the other odd states' moving part with the nuclei's energy in its denominators (micro-units)")
                    print("the lowest odd state's share of the sum rule, 2 p_1^2 / gap_1, at R = 1, 2, 3, 4, 6: " + ", ".join(f"{2 * float(P1_s(R_)) ** 2 / float(G1g_s(R_)):.4f}" for R_ in (1.0, 2.0, 3.0, 4.0, 6.0)))
                    print("ion   the other odd states in all   of which the moving part   its denominators' first correction   the whole unlike effect with it   the true effect   ratio before   ratio with it   smallest sum of p^2 / gap^2 over the other states inside R = 8")
                    chk = two_curves(MP_, MD_, odd_own=True)
                    print(f"HD+ v = 0   {1e6 * chk[2]:+.5f}   {1e6 * chk[4]:+.5f}   {1e6 * chk[5]:+.5f}   {1e6 * (chk[0] + chk[2] + chk[5]):+.5f}   (the count: -0.0769)   {chk[6]:+.4f}", flush=True)
                    for name, M1, M2, true_ in (("pdμ", tb.M_P, tb.M_D, -1221.4), ("ptμ", tb.M_P, tb.M_T, -2199.7), ("dtμ", tb.M_D, tb.M_T, -143.9)):
                        c_ = two_curves(M1 / mu_, M2 / mu_, odd_own=True)
                        print(f"{name}   {1e6 * c_[2]:+.2f}   {1e6 * c_[4]:+.2f}   {1e6 * c_[5]:+.2f}   {1e6 * (c_[0] + c_[2] + c_[5]):+.2f}   {true_:+.1f}   {(c_[0] + c_[2]) * 1e6 / true_:.3f}   {(c_[0] + c_[2] + c_[5]) * 1e6 / true_:.3f}   {c_[6]:+.4f}", flush=True)
                    print("H150, the two curves together up the DT+ ladder (micro-units)")
                    print("v   the two curves together with the other odd states   the count (moving, standing and mixed)   off the line by the count   off the line by the two curves   the odd curve's share")
                    dtc = chain_levels(tb.M_D, tb.M_T, len(ladder_dt))
                    for k in range(len(ladder_dt)):
                        c_ = two_curves(tb.M_D, tb.M_T, lev=k, odd_own=True)
                        base = 1e6 * (ladder_dt[k] - dtc[k][0]) - float(line_hi(ladder_dt[k]))
                        print(f"{k:2d}   {1e6 * (c_[0] + c_[2]):+.4f}   {1e6 * (dtc[k][1] + dtc[k][2]):+.4f}   {base - 1e6 * (dtc[k][1] + dtc[k][2]):+.4f}   {base - 1e6 * (c_[0] + c_[2]):+.4f}   {c_[3]:.2e}", flush=True)
                    print("A first look for the next test (not a test; supposed beforehand: the second odd state holds more than half of the other odd states' standing sum at R = 2 to 4)")
                    print("R   index of the lowest state with an amplitude (0 = the lowest excited state)   the standing sum over the other odd states   the second odd state's part of it   its share   its gap   the lowest odd state's gap   its part of the moving sum   states with an amplitude")
                    for R_ in (1.0, 2.0, 3.0, 4.0, 6.0):
                        i_ = int(np.argmin(np.abs(ug - R_)))
                        rest_ = ul[i_, 1] - ul[i_, 9]
                        print(f"{ug[i_]:.1f}   {ul[i_, 12]:.0f}   {rest_:.4f}   {ul[i_, 13]:.4f}   {ul[i_, 13] / rest_:.3f}   {ul[i_, 14]:.4f}   {ul[i_, 8]:.4f}   {ul[i_, 15]:.4f}   {ul[i_, 16]:.0f}", flush=True)
                    print("H152, a ladder of masses: the chain against the whole problem solved at once (micro-units of the light particle's unit)")
                    lad = [(f"p:d x {lam_}", lam_ * tb.M_P / mu_, lam_ * tb.M_D / mu_) for lam_ in (1, 2, 4, 8)] + [("p:t x 4", 4 * tb.M_P / mu_, 4 * tb.M_T / mu_), ("d:t x 4", 4 * tb.M_D / mu_, 4 * tb.M_T / mu_)]
                    sp_ = (("lowest even state alone", 1, 0, 0.0), ("all even states", None, 0, 0.0), ("two curves", 1, 1, 1.0), ("all odd, lowest even", 1, None, 1.0), ("all even, lowest odd", None, 1, 1.0), ("all states", None, None, 1.0))
                    dir_ = _whole_run(tuple((nm_, M1, M2, sp_) for nm_, M1, M2 in lad), 0.02, 799, 0.0)
                    print("masses   M + m/2   the chain: two curves, the other odd states, the whole   direct: two curves, all states   chain over direct   F^2 far apart   (chain / direct - 1) (M + m/2)")
                    for nm_, M1, M2 in lad:
                        M = 2 * M1 * M2 / (M1 + M2)
                        c_ = two_curves(M1, M2, odd_own=True)
                        d2_c = 1e6 * (dir_[(nm_, "two curves")][0] - dir_[(nm_, "lowest even state alone")][0])
                        dall = 1e6 * (dir_[(nm_, "all states")][0] - dir_[(nm_, "all even states")][0])
                        F2 = ((1 + 1 / M1) * (1 + 1 / M2) / (1 + 0.5 / M) ** 2) ** 2
                        ratio = 1e6 * (c_[0] + c_[2]) / dall
                        print(f"RESULT {nm_}   {M + 0.5:.3f}   {1e6 * c_[0]:+.3f}, {1e6 * c_[2]:+.3f}, {1e6 * (c_[0] + c_[2]):+.3f}   {d2_c:+.3f}, {dall:+.3f}   {ratio:.4f}   {F2:.4f}   {(ratio - 1) * (M + 0.5):.3f}", flush=True)
                        dodd = 1e6 * (dir_[(nm_, "all odd, lowest even")][0] - dir_[(nm_, "lowest even state alone")][0])
                        dev = 1e6 * (dir_[(nm_, "all even, lowest odd")][0] - dir_[(nm_, "all even states")][0])
                        ev_route, odd_route, both = dev - d2_c, (dodd - d2_c) - 1e6 * c_[2], dall - dodd - dev + d2_c
                        print(f"PIECES {nm_}   through the other even states {ev_route:+.3f}   through the other odd states (direct, less the chain's second order) {odd_route:+.3f}   the two together beyond their sum {both:+.3f}   each over the two curves' effect, times M + m/2: {-ev_route / d2_c * (M + 0.5):.3f}, {-odd_route / d2_c * (M + 0.5):.3f}, {-both / d2_c * (M + 0.5):.3f}; the odd one times the square root instead: {-odd_route / d2_c * np.sqrt(M + 0.5):.3f}", flush=True)


def reading_the_grains(seeds=(123, 2)):
    """H123: reading real grains. In the steady field of H120 a grain that stands against the field
    (not written, "up") is nearer its threshold than one that stands with it (written, "down"), so
    a strain pulse too weak to turn anything makes the up grain lean much further. The lean changes
    m_z^2, and by the same coupling that lets strain act on the grain, a change of m_z^2 strains the
    material: the grain answers with sound, and the array listens the way it sends (H118). The
    reading stream is the stream of H121 at reduced strength: the full sum lowers the hold by 0.2
    or 0.3 (the threshold is 0.4). Forty cells with random bits, 86 other points (all up), pulses
    10 of the grain's time units wide, reads one pulse length apart.
    Predictions, written before the run. (a) One grain on a quiet block: the dip of m_z^2 of an up
    grain is 4 to 8 times that of a down grain at the strength 0.3 and 2 to 4 times at 0.2; both
    grains are back in their state afterwards. (b) The stream of forty reads at the strength 0.3:
    at least 36 of 40 bits read right, and at most 2 up grains turned by the reading itself (the
    passing pulses lift the sum at a cell toward the threshold). At 0.2: no grain turned, and at
    least 30 of 40 bits right (less contrast).
    Added after the first run, in which the stream read 20 to 29 of 40 right: each grain alone
    answered rightly (39 and 40 of 40 by its own dip), but the dips of all the other grains, all
    of one sign and each lasting longer than a pulse, pile up at the listener into a slowly
    changing level as large as the dip looked for. Taking the lowest level was the fault. A small
    sender's sound carries no level in any case (H124), so the listener must go by the shape: the
    heard signal around each cell's moment is fitted with the quiet up grain's answer plus a level
    and a slope, and the bit is read from how much of the quiet answer is there (the line halfway
    between the quiet up grain's 1 and the quiet down grain's share)."""
    g_ = np.linspace(0, 1, 5)
    S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
    N, w, width = len(S), 0.01, 10.0
    scale, dt, rec = width / w, 0.05, 10
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    d45 = np.array([np.sin(np.pi / 4), 0.0, -np.cos(np.pi / 4)])
    tt = np.arange(0.9, 3.6, w / 5)
    def follow(E, up):
        m = np.where(up[:, None], 1.0, -1.0) * np.tile([1e-3, 0.0, 1.0], (len(up), 1)) / np.sqrt(1 + 1e-6)
        def rhs(m_, tau):
            x = (tau - 60.0) / scale / (w / 5)
            i = int(np.clip(np.floor(x), 0, len(tt) - 2))
            f = min(max(x - i, 0.0), 1.0)
            e = (1 - f) * E[:, i] + f * E[:, i + 1] if x >= 0 else 0.0 * E[:, 0]
            h = 0.3 * min(tau / 50.0, 1.0) * d45[None] + np.stack([0 * m_[:, 2], 0 * m_[:, 2], (1 - e) * m_[:, 2]], axis=1)
            mxh = np.cross(m_, h)
            return -(mxh + 0.1 * np.cross(m_, mxh)) / 1.01
        out, rest = [], None
        for k in range(int((60.0 + (tt[-1] - tt[0]) * scale + 100.0) / dt)):
            tau = k * dt
            if tau >= 60.0 and rest is None:
                rest = m[:, 2] ** 2
            if rest is not None and k % rec == 0:
                out.append(m[:, 2] ** 2 - rest)
            k1 = rhs(m, tau); k2 = rhs(m + dt / 2 * k1, tau + dt / 2); k3 = rhs(m + dt / 2 * k2, tau + dt / 2); k4 = rhs(m + dt * k3, tau + dt)
            m = m + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            m /= np.linalg.norm(m, axis=1)[:, None]
        s = np.array(out).T
        return m[:, 2], s, tt[0] + (60.0 + dt * rec * np.arange(s.shape[1]) - 60.0) / scale
    off = np.linspace(-3 * w, 4 * w, 71)
    print("(a) one grain on a quiet block")
    ref = {}
    for full in (0.2, 0.3, 0.35):
        E = np.tile(full * shape((tt - 2.0) / w), (2, 1))
        mz, s, ts = follow(E, np.array([True, False]))
        tmpl, tdn = np.interp(2.0 + off, ts, s[0]), np.interp(2.0 + off, ts, s[1])
        X = np.stack([tmpl, np.ones(len(off)), off / w], axis=1)
        ref[full] = (s[0].min(), s[1].min(), X, float(np.linalg.lstsq(X, tdn, rcond=None)[0][0]))
        print(f"    strength {full}: dip of m_z^2, up grain {s[0].min():+.4f}, down grain {s[1].min():+.4f}, ratio {s[0].min() / s[1].min():.1f}; m_z afterwards {mz[0]:+.3f}, {mz[1]:+.3f}", flush=True)
    print("(b) the stream of forty reads, heard by the array listening the way it sends")
    print("    strength   set   up cells   by the lowest level: bits right; up cells' answers; down cells' answers; the line   by the fit to the quiet answer: bits right; up cells' shares; down cells' shares; the line   largest lowering of the hold at a cell   cells turned by the reading   other points turned, of 86")
    for full in (0.2, 0.3):
        thr = (ref[full][0] + ref[full][1]) / 2
        X, line = ref[full][2], 0.5 * (1 + ref[full][3])
        for seed in seeds + (3,):
            rng = np.random.default_rng(seed)
            T = 0.25 + 0.5 * rng.random((40, 3))
            pts = 0.25 + 0.5 * rng.random((100, 3))
            pts = pts[np.min(np.linalg.norm(pts[:, None, :] - T[None], axis=2), axis=1) > 5 * w]
            bits = rng.integers(0, 2, 40).astype(bool)               # True: written, the grain is down
            P = np.concatenate([T, pts])
            up = np.concatenate([~bits, np.ones(len(pts), bool)])
            dT = np.linalg.norm(T[:, None, :] - S[None], axis=2)
            dP = np.linalg.norm(P[:, None, :] - S[None], axis=2)
            tk = 2.0 + 0.01 * np.arange(40)
            arr = ((tk[:, None] - dT)[None] + dP[:, None, :]).reshape(len(P), -1)
            amp = (dT[None] / dP[:, None, :]).reshape(len(P), -1)
            E = np.zeros((len(P), len(tt)))
            for p in range(len(P)):
                for i0 in range(0, len(tt), 300):
                    E[p, i0:i0 + 300] = np.sum(amp[p][None] * shape((tt[i0:i0 + 300, None] - arr[p][None]) / w), axis=1)
            E *= full / N
            mz, s, ts = follow(E, up)
            ans, share = np.zeros(40), np.zeros(40)
            for k in range(40):
                taus = tk[k] + off
                tot = np.zeros(len(off))
                for p in range(len(P)):
                    tot += np.sum(np.interp(taus[:, None] + dT[k][None] - dP[p][None], ts, s[p], left=0.0, right=0.0) / dP[p][None], axis=1)
                tot /= np.sum(1 / dT[k])
                ans[k] = tot[10:51].min()                            # the lowest level within two pulse lengths of the moment
                share[k] = np.linalg.lstsq(X, tot, rcond=None)[0][0]
            a_up, a_dn, f_up, f_dn = ans[~bits], ans[bits], share[~bits], share[bits]
            turned = (mz[:40] < 0) & ~bits
            print(f"    {full}        {seed:3d}   {int((~bits).sum()):2d}         {int(((ans < thr) == ~bits).sum()):2d} of 40; {a_up.max():+.3f} to {a_up.min():+.3f}; {a_dn.max():+.3f} to {a_dn.min():+.3f}; {thr:+.3f}          "
                  f"{int(((share > line) == ~bits).sum()):2d} of 40; {f_up.min():+.3f} to {f_up.max():+.3f}; {f_dn.min():+.3f} to {f_dn.max():+.3f}; {line:.3f}          {E[:40].max():.3f}              {int(turned.sum())}                {int((mz[40:] < 0).sum())}", flush=True)


def push_without_pull():
    """H124: can a sender in a solid push without pulling? (Open in the queue since H113: the
    one-signed pulses that kept a stream clean with few senders need it.) A sender is a ball of
    radius a whose surface moves in and out; outside it the pressure is g(t - (r - a)) / r (speed
    of sound 1, density 1). Claim: for every motion that ends at rest the pressure far away adds up
    to nothing over time, push and pull of equal area, whatever the size of the ball; so no sender
    pushes without pulling. What a sender can do is spread the pull thin: the surface condition
    gives g' + g / a = a u'(t), u the surface's speed, so a ball much larger than the pulse length,
    pushed out and left out, sends a push shaped like u and a pull that lasts the time a, the time
    sound takes to cross it: weaker than the push by about (pulse length) / a.
    Predictions, written before the run. For balls of radius 0.2, 1, 5 and 25 pulse lengths and the
    two motions "out and stay" and "out and back": the time sum of the far pressure is under 1 % of
    the time sum of its size, in every case. The largest pull against the largest push: out and
    stay, over 0.9 for the ball of 0.2 and under 0.1 for the ball of 25; out and back, over 0.5 at
    every size. The pressure is found by stepping the wave equation outward from the moving
    surface on a grid, and compared with the solution of g' + g / a = a u'."""
    w = 1.0                                                           # pulse length
    stay = lambda t: np.exp(-(t - 5 * w) ** 2 / (2 * w * w))          # the surface's speed: out, and stays out
    back = lambda t: -(t - 5 * w) / w * np.exp(-(t - 5 * w) ** 2 / (2 * w * w)) * np.exp(0.5)   # out and back again
    print("ball's radius (pulse lengths)   motion         time sum of the far pressure / time sum of its size   largest pull / largest push   (from g' + g/a = a u')   the grid against that solution, largest difference / largest push")
    for a in (0.2, 1.0, 5.0, 25.0):
        for name, u in (("out and stay", stay), ("out and back", back)):
            h = 0.02
            T = 10 * w + 12 * a + 20.0
            L = T + 2.0                                               # nothing comes back from the far end in the time T
            r = a + h * np.arange(int(L / h) + 1)
            dtt = h / 2
            # r p = f obeys f_tt = f_rr; at the surface p_r = -u'(t), so f_r = f / a - a u'(t)
            f0 = np.zeros(len(r)); f1 = np.zeros(len(r))
            i_obs = int(1.0 / h)                                      # watched one unit outside the surface
            rec = []
            du = lambda t: (u(t + 1e-4) - u(t - 1e-4)) / 2e-4
            for k in range(int(T / dtt)):
                t = k * dtt
                f2 = np.empty_like(f1)
                f2[1:-1] = 2 * f1[1:-1] - f0[1:-1] + (dtt / h) ** 2 * (f1[2:] - 2 * f1[1:-1] + f1[:-2])
                f2[-1] = 0.0
                ghost = f1[1] - 2 * h * (f1[0] / a - a * du(t))        # the surface condition, centred
                f2[0] = 2 * f1[0] - f0[0] + (dtt / h) ** 2 * (f1[1] - 2 * f1[0] + ghost)
                f0, f1 = f1, f2
                rec.append(f1[i_obs])
            g_grid = np.array(rec)
            tg = dtt * (np.arange(len(rec)) + 1) - r[i_obs] + a       # the time at the surface
            # the surface equation, stepped finely
            ts = np.arange(0.0, T, 0.002)
            g = np.zeros(len(ts))
            for i in range(1, len(ts)):
                tm = ts[i - 1] + 0.001
                k1 = -g[i - 1] / a + a * du(ts[i - 1])
                k2 = -(g[i - 1] + 0.002 * k1 / 2) / a + a * du(tm)
                g[i] = g[i - 1] + 0.002 * k2
            keep = tg > 0
            diff = np.max(np.abs(g_grid[keep] - np.interp(tg[keep], ts, g))) / np.max(g)
            print(f"   {a:5.1f}                         {name}   {np.sum(g_grid) / np.sum(np.abs(g_grid)):+.4f}                                              {-g_grid.min() / g_grid.max():.3f}                        {-g.min() / g.max():.3f}                 {diff:.4f}", flush=True)


def grains_and_heat(seed=125):
    """H125: do the grains stand heat? H119 to H123 left heat out. A grain that stands against the
    steady field of 0.3 is held by a lower hump than the 0.5 of a grain in no field (energies in
    units of the grain's anisotropy field times its moment, 2 K V), and heat takes it over the hump
    at the rate f0 exp(-hump / eps), eps the heat energy kT in the same unit. Reading and the
    strays of writing lower the hump further for the length of a pulse.
    Predictions, written before the run. (1) The hump of the grain against the field is between
    0.11 and 0.14 (the rule 0.5 (1 - h / threshold)^1.5 gives 0.126; rule from memory), and that of
    the grain with the field is over 0.7. (2) Our noise is right: in no field the mean of m_z^2 at
    eps = 0.1 is within 1 % of the Boltzmann value. (3) Grains against the field cross at rates
    that follow exp(-hump / eps) for hump / eps from 3 to 6 (slope between -0.85 and -1.15), with
    f0 between 0.01 and 1 per time unit. (4) What follows, with f0 from (3): ten years' keeping
    needs hump / eps near 40, a grain of about 25 nm for an anisotropy field of 0.1 tesla and a
    magnetisation of 1 tesla (typical values, from memory); for that grain a read at strength 0.3
    turns of the order of one grain in a thousand, and the worst stray of a write (hold lowered by
    0.37) turns more than one in ten; a grain of 60 nm brings both under one in a million."""
    from scipy.optimize import minimize_scalar, brentq
    from scipy.integrate import quad
    from scipy import constants as C
    rng = np.random.default_rng(seed)
    alpha = 0.1
    def hump(k, h=0.3, against=True):
        # in the plane of the axis and the field: energy -k/2 cos^2 + h cos(theta + 45 deg); theta = 0 is "up", against the field
        e_ = lambda th: -k / 2 * np.cos(th) ** 2 + h * np.cos(th + np.pi / 4)
        th = np.linspace(-np.pi, np.pi, 20001)
        v = e_(th)
        mins = [i for i in range(1, len(th) - 1) if v[i] < v[i - 1] and v[i] <= v[i + 1]]
        maxs = [i for i in range(1, len(th) - 1) if v[i] > v[i - 1] and v[i] >= v[i + 1]]
        if len(mins) < 2:
            return 0.0
        i_up = min(mins, key=lambda i: abs(th[i]))                    # the well near theta = 0
        i_dn = max(mins, key=lambda i: abs(th[i]))
        low = min(v[i] for i in maxs)                                 # the lower of the two humps
        return float(low - v[i_up]) if against else float(low - v[i_dn])
    print("(1) the hump (zero field: 0.5)")
    for k_ in (1.0, 0.8, 0.7, 0.63):
        print(f"    hold {k_:.2f}: grain against the field {hump(k_):.4f} (rule {0.5 * k_ * max(1 - 0.3 / (0.5 * k_), 0) ** 1.5:.4f}), grain with the field {hump(k_, against=False):.4f}", flush=True)
    def step(m, k, h, eps, dt):
        hT = np.sqrt(2 * alpha * eps / dt) * rng.standard_normal(m.shape)
        def f(m_):
            H = h[None] + hT
            H = H + np.stack([0 * m_[:, 2], 0 * m_[:, 2], k * m_[:, 2]], axis=1)
            a = np.stack([m_[:, 1] * H[:, 2] - m_[:, 2] * H[:, 1], m_[:, 2] * H[:, 0] - m_[:, 0] * H[:, 2], m_[:, 0] * H[:, 1] - m_[:, 1] * H[:, 0]], axis=1)
            b = np.stack([m_[:, 1] * a[:, 2] - m_[:, 2] * a[:, 1], m_[:, 2] * a[:, 0] - m_[:, 0] * a[:, 2], m_[:, 0] * a[:, 1] - m_[:, 1] * a[:, 0]], axis=1)
            return -(a + alpha * b) / (1 + alpha * alpha)
        f1 = f(m)
        mp = m + dt * f1
        mp /= np.linalg.norm(mp, axis=1)[:, None]
        m = m + dt / 2 * (f1 + f(mp))
        return m / np.linalg.norm(m, axis=1)[:, None]
    n = 3000
    m = np.tile([0.0, 0.0, 1.0], (n, 1))
    acc, cnt = 0.0, 0
    for i in range(int(400 / 0.02)):
        m = step(m, 1.0, np.zeros(3), 0.1, 0.02)
        if i * 0.02 > 100 and i % 10 == 0:
            acc += np.mean(m[:, 2] ** 2); cnt += 1
    boltz = quad(lambda x: x * x * np.exp((x * x - 1) / 0.2), -1, 1)[0] / quad(lambda x: np.exp((x * x - 1) / 0.2), -1, 1)[0]
    print(f"(2) no field, eps = 0.1: mean of m_z^2 {acc / cnt:.4f}, Boltzmann {boltz:.4f}", flush=True)
    d45 = np.array([np.sin(np.pi / 4), 0.0, -np.cos(np.pi / 4)])
    hb = hump(1.0)
    th0 = minimize_scalar(lambda th: -0.5 * np.cos(th) ** 2 + 0.3 * np.cos(th + np.pi / 4), bounds=(-1.0, 0.5), method="bounded").x
    print("(3) grains against the field, crossing by heat")
    print("    hump / eps   crossed, of 3000   in the time   rate per time unit   rate / exp(-hump / eps)")
    xs, ys = [], []
    for ratio, T in ((3.0, 300.0), (4.0, 600.0), (5.0, 1200.0), (6.0, 2400.0)):
        eps = hb / ratio
        m = np.tile([np.sin(th0), 0.0, np.cos(th0)], (n, 1))
        crossed = np.zeros(n, bool)
        for i in range(int(T / 0.02)):
            m = step(m, 1.0, 0.3 * d45, eps, 0.02)
            if i % 25 == 0:
                crossed |= m[:, 2] < -0.5
        rate = -np.log(1 - crossed.mean()) / T
        xs.append(ratio); ys.append(np.log(rate))
        print(f"    {ratio:.0f}            {int(crossed.sum()):4d}               {T:.0f}          {rate:.5f}             {rate * np.exp(ratio):.3f}", flush=True)
    slope, lnf0 = np.polyfit(xs, ys, 1)
    f0 = float(np.exp(lnf0))
    print(f"    slope of ln(rate) against hump / eps: {slope:.3f}; f0 = {f0:.3f} per time unit")
    print("(4) what follows (anisotropy field 0.1 T and magnetisation 1 T assumed, room temperature 300 K; f0 from (3), the slope taken as -1)")
    Bk, Bs = 0.1, 1.0
    unit_t = 1 / (C.physical_constants["electron gyromag. ratio"][0] * Bk)
    unit_E = lambda side: Bk * Bs / C.mu_0 * side ** 3              # 2 K V, joule
    kT = C.k * 300.0
    f0s = f0 / unit_t
    need = np.log(f0s * 10 * 365.25 * 86400)
    side10 = (need * kT / (hb * Bk * Bs / C.mu_0)) ** (1 / 3)
    print(f"    time unit {unit_t * 1e12:.1f} ps; f0 = {f0s:.2e} per second; ten years' keeping (one chance in e) needs hump / kT = {need:.1f}: a grain of side {side10 * 1e9:.1f} nm")
    pulse = 10 * unit_t
    print("    grain's side (nm)   hump / kT at rest   years to cross at rest   chance of turning in one read at 0.2   at 0.3   in the worst stray of a write (0.37)")
    for side in (side10, 40e-9, 60e-9, 100e-9):
        e_ = kT / unit_E(side)
        ch = lambda k_: 1 - np.exp(-f0s * np.exp(-hump(k_) / e_) * pulse)
        lg = hb / e_ / np.log(10) - np.log10(f0s * 365.25 * 86400)   # log10 of the years
        print(f"    {side * 1e9:6.1f}              {hb / e_:7.1f}             10^{lg:.0f}                 {ch(0.8):.1e}                              {ch(0.7):.1e}  {ch(0.63):.1e}", flush=True)
    print(f"    grains of side 60 nm in a cell of side 1.7 micrometres (half a pulse length of sound, H119): {(1.7e-6 / 60e-9) ** 3:.0f}")


def cells_of_many_grains(seeds=(126, 4, 5)):
    """H126: a cell of many grains that are not alike. H125 put some 23 000 grains in a cell; real
    grains differ in how strongly their axis holds. A grain whose hold is k (1 on average) turns in
    the steady field 0.3 when the strain lowers its hold to 0.6, that is by k - 0.6: 0.4 for the
    average grain, more for a firmer one. In the writing stream of H121 (98 senders, forty writes
    one pulse length apart, the full sum lowering the hold by 0.667) the lowering at a target is
    not exactly the full sum and at other points not nothing, so with a spread of holds some grains
    of a target cell stay and some grains elsewhere turn. Each grain is taken as turned when the
    largest lowering at its place passes its own k - 0.6 (H121: the grains follow the ideal
    threshold). Holds are spread as a bell curve of width s.
    Predictions, written before the run. The smallest of the largest lowerings at the forty targets
    is between 0.42 and 0.50, and the largest at 400 other points between 0.34 and 0.39 (H115: at
    most 0.93 of the threshold). So for a spread of 2 % the worst target cell has over 0.8 of its
    grains turned and the worst other place under 0.1; for 5 % over 0.65 and under 0.35; for 10 %
    the two are within 0.3 of each other. Averaged over all cells and places the picture is far
    better: at 5 % over 0.95 of the grains in target cells and under 0.01 elsewhere."""
    from scipy.special import erf
    g_ = np.linspace(0, 1, 5)
    S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
    N, w, full = len(S), 0.01, 0.4 / 0.6
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    Phi = lambda x: 0.5 * (1 + erf(x / np.sqrt(2)))
    print("set   largest lowering at the targets (smallest, mean)   at 400 other places (largest, mean)   share of grains turned, for the spreads 2 %, 5 %, 10 %: worst target cell / worst other place;   mean over target cells / mean over other places")
    for seed in seeds:
        rng = np.random.default_rng(seed)
        T = 0.25 + 0.5 * rng.random((40, 3))
        pts = 0.25 + 0.5 * rng.random((460, 3))
        pts = pts[np.min(np.linalg.norm(pts[:, None, :] - T[None], axis=2), axis=1) > 5 * w][:400]
        P = np.concatenate([T, pts])
        dT = np.linalg.norm(T[:, None, :] - S[None], axis=2)
        dP = np.linalg.norm(P[:, None, :] - S[None], axis=2)
        tk = 2.0 + 0.01 * np.arange(40)
        arr = ((tk[:, None] - dT)[None] + dP[:, None, :]).reshape(len(P), -1)
        amp = (dT[None] / dP[:, None, :]).reshape(len(P), -1)
        tt = np.arange(0.9, 3.6, w / 5)
        top = np.zeros(len(P))
        for p in range(len(P)):
            for i0 in range(0, len(tt), 300):
                top[p] = max(top[p], np.max(np.sum(amp[p][None] * shape((tt[i0:i0 + 300, None] - arr[p][None]) / w), axis=1)))
        top *= full / N
        a, b = top[:40], top[40:]
        txt = ""
        for sp in (0.02, 0.05, 0.10):
            fa, fb = Phi((a - 0.4) / sp), Phi((b - 0.4) / sp)
            txt += f"   {fa.min():.3f} / {fb.max():.3f};   {fa.mean():.4f} / {fb.mean():.5f}"
        print(f"{seed:3d}   {a.min():.3f}, {a.mean():.3f}                                 {b.max():.3f}, {b.mean():.3f}                 {txt}", flush=True)
    # Second part, added after the first: with 400 other places instead of the 86 of H115 and H121 the largest lowering
    # passed the threshold 0.4 at one place in two of three sets (0.403, 0.410). "No other point turned" was a statement
    # about 86 points. How often, and how it goes with the number of writes at once: 2000 other places, two sets. The field
    # at a place is a sum of many passing pulses; its size goes as the root of the number in flight. Predicted before this
    # run: with forty writes at once 1 to 3 places in a thousand pass 0.4; with twenty and with ten, none of 2000.
    print("writes at once   set   targets' largest lowering (smallest)   other places: largest; share past 0.4; share past 0.36; typical (root mean square over the run at 50 places)")
    for nw in (10, 20, 40):
        for seed in seeds[:2]:
            rng = np.random.default_rng(seed)
            T = 0.25 + 0.5 * rng.random((40, 3))[:nw]
            pts = 0.25 + 0.5 * rng.random((2300, 3))
            pts = pts[np.min(np.linalg.norm(pts[:, None, :] - T[None], axis=2), axis=1) > 5 * w][:2000]
            P = np.concatenate([T, pts])
            dT = np.linalg.norm(T[:, None, :] - S[None], axis=2)
            dP = np.linalg.norm(P[:, None, :] - S[None], axis=2)
            tk = 2.0 + 0.01 * np.arange(nw)
            arr = ((tk[:, None] - dT)[None] + dP[:, None, :]).reshape(len(P), -1)
            amp = (dT[None] / dP[:, None, :]).reshape(len(P), -1)
            tt = np.arange(0.9, 3.6, w / 5)
            top, sq = np.zeros(len(P)), []
            for p in range(len(P)):
                lo, hi = arr[p].min() - 4 * w, arr[p].max() + 4 * w
                t_ = tt[(tt > lo) & (tt < hi)]
                for i0 in range(0, len(t_), 300):
                    v = np.sum(amp[p][None] * shape((t_[i0:i0 + 300, None] - arr[p][None]) / w), axis=1)
                    top[p] = max(top[p], v.max())
                    if nw <= p < nw + 50:
                        sq.append(v)
            top *= full / N
            a, b_ = top[:nw], top[nw:]
            print(f"   {nw:2d}            {seed:3d}   {a.min():.3f}                                  {b_.max():.3f};  {np.mean(b_ >= 0.4):.4f};  {np.mean(b_ >= 0.36):.4f};  {full / N * np.sqrt(np.mean(np.concatenate(sq) ** 2)):.4f}", flush=True)


def whole_chain_with_grains(seeds=(127, 6)):
    """H127: the whole chain with real grains, one after the other in the same block: write a
    pattern, read it, erase it, read again. Forty cells with random bits and 86 other points, all
    grains up at the start, 98 senders, pulses 10 of the grain's time units wide, everything in
    streams one pulse length apart. (1) Write: the steady field 0.3 on; a stream of writes (full
    sum lowering the hold by 0.667) at the cells whose bit is 1. (2) Read: a stream of forty reads
    at the strength 0.2, heard by the array listening the way it sends and read by the answer's
    shape (H123). (3) Erase: the steady field turned the other way, and the same stream of writes
    at the same cells. (4) The field back, and the forty cells read again.
    Predictions, written before the run. (1) Every cell with bit 1 is turned and no other grain.
    (2) At least 38 of 40 bits are read right and no grain is turned by the reading. (3) Every
    written cell is back up and no other grain has moved (the others stand with the turned field).
    (4) At least 38 of 40 cells are read as empty."""
    g_ = np.linspace(0, 1, 5)
    S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
    N, w, width = len(S), 0.01, 10.0
    scale, dt, rec = width / w, 0.05, 10
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    d45 = np.array([np.sin(np.pi / 4), 0.0, -np.cos(np.pi / 4)])
    tt = np.arange(0.9, 3.6, w / 5)
    off = np.linspace(-3 * w, 4 * w, 71)
    def follow(E, m, s_from, s_to):
        m = m.copy()
        def rhs(m_, tau):
            x = (tau - 60.0) / scale / (w / 5)
            i = int(np.clip(np.floor(x), 0, len(tt) - 2))
            f = min(max(x - i, 0.0), 1.0)
            e = (1 - f) * E[:, i] + f * E[:, i + 1] if x >= 0 else 0.0 * E[:, 0]
            h = 0.3 * (s_from + (s_to - s_from) * min(tau / 50.0, 1.0)) * d45[None] + np.stack([0 * m_[:, 2], 0 * m_[:, 2], (1 - e) * m_[:, 2]], axis=1)
            mxh = np.cross(m_, h)
            return -(mxh + 0.1 * np.cross(m_, mxh)) / 1.01
        out, rest = [], None
        for k in range(int((60.0 + (tt[-1] - tt[0]) * scale + 100.0) / dt)):
            tau = k * dt
            if tau >= 60.0 and rest is None:
                rest = m[:, 2] ** 2
            if rest is not None and k % rec == 0:
                out.append(m[:, 2] ** 2 - rest)
            k1 = rhs(m, tau); k2 = rhs(m + dt / 2 * k1, tau + dt / 2); k3 = rhs(m + dt / 2 * k2, tau + dt / 2); k4 = rhs(m + dt * k3, tau + dt)
            m = m + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            m /= np.linalg.norm(m, axis=1)[:, None]
        s = np.array(out).T
        return m, s, tt[0] + dt * rec * np.arange(s.shape[1]) / scale
    start = lambda n: np.tile([1e-3, 0.0, 1.0], (n, 1)) / np.sqrt(1 + 1e-6)
    # the quiet answers at the reading strength
    m2 = start(2); m2[1] *= -1
    _, s, ts = follow(np.tile(0.2 * shape((tt - 2.0) / w), (2, 1)), m2, 0.0, 1.0)
    tmpl, tdn = np.interp(2.0 + off, ts, s[0]), np.interp(2.0 + off, ts, s[1])
    X = np.stack([tmpl, np.ones(len(off)), off / w], axis=1)
    line = 0.5 * (1 + float(np.linalg.lstsq(X, tdn, rcond=None)[0][0]))
    for seed in seeds:
        rng = np.random.default_rng(seed)
        T = 0.25 + 0.5 * rng.random((40, 3))
        pts = 0.25 + 0.5 * rng.random((100, 3))
        pts = pts[np.min(np.linalg.norm(pts[:, None, :] - T[None], axis=2), axis=1) > 5 * w]
        bits = rng.integers(0, 2, 40).astype(bool)
        P = np.concatenate([T, pts])
        dP = np.linalg.norm(P[:, None, :] - S[None], axis=2)
        def field(cells, strength):
            dT = dP[cells]
            tk = 2.0 + 0.01 * np.arange(len(cells))
            arr = ((tk[:, None] - dT)[None] + dP[:, None, :]).reshape(len(P), -1)
            amp = (dT[None] / dP[:, None, :]).reshape(len(P), -1)
            E = np.zeros((len(P), len(tt)))
            for p in range(len(P)):
                for i0 in range(0, len(tt), 300):
                    E[p, i0:i0 + 300] = np.sum(amp[p][None] * shape((tt[i0:i0 + 300, None] - arr[p][None]) / w), axis=1)
            return E * strength / N
        def listen(s, ts):
            share = np.zeros(40)
            for k in range(40):
                taus = 2.0 + 0.01 * k + off
                tot = np.zeros(len(off))
                for p in range(len(P)):
                    tot += np.sum(np.interp(taus[:, None] + dP[k][None] - dP[p][None], ts, s[p], left=0.0, right=0.0) / dP[p][None], axis=1)
                share[k] = np.linalg.lstsq(X, tot / np.sum(1 / dP[k]), rcond=None)[0][0]
            return share > line                                      # True: read as up (empty)
        ones = np.flatnonzero(bits)
        E_w, E_r = field(ones, 0.4 / 0.6), field(np.arange(40), 0.2)
        down = lambda m: m[:, 2] < 0
        want = np.concatenate([bits, np.zeros(len(pts), bool)])
        m1, _, _ = follow(E_w, start(len(P)), 0.0, 1.0)
        m2, s, ts = follow(E_r, m1, 1.0, 1.0)
        r2 = listen(s, ts)
        m3, _, _ = follow(E_w, m2, 1.0, -1.0)
        m4, s, ts = follow(E_r, m3, -1.0, 1.0)
        r4 = listen(s, ts)
        print(f"set {seed}: {len(ones)} cells to write, {len(pts)} other points")
        print(f"    (1) written: {int((down(m1)[:40] & bits).sum())} of {len(ones)} turned; other cells turned {int((down(m1)[:40] & ~bits).sum())}, other points turned {int(down(m1)[40:].sum())}")
        print(f"    (2) read: {int((r2 == ~down(m1)[:40]).sum())} of 40 bits right (against the pattern meant: {int((r2 == ~bits).sum())}); grains changed by the reading {int((down(m2) != down(m1)).sum())}")
        print(f"    (3) erased: {int(down(m3)[:40].sum())} cells still down, other points down {int(down(m3)[40:].sum())}")
        print(f"    (4) read again: {int(r4.sum())} of 40 read as empty; grains changed {int((down(m4) != down(m3)).sum())}", flush=True)


def strays_by_senders_and_places(part=None):
    """H128: how many writes at once, honestly. H126 found the worst stray among 2000 places past
    the threshold with forty writes in flight and at 0.8 of it with twenty (98 senders), and did
    not carry the tail further. Two questions. (a) Does twenty at once stand with ten times as many
    places? 98 senders, twenty writes, 20 000 other places, two sets. (b) Does the number of writes
    at once go as the number of senders? The typical field at a place is the root of the pulses in
    flight over the number of senders, so as the root of writes / senders: 218 senders (a 7 x 7 x 7
    lattice on the faces) with forty writes should be as 98 senders with eighteen.
    Predictions, written before the run. (a) The worst of 20 000 places is between 0.32 and 0.37
    and none is past 0.4 (the worst of 2000 was 0.32 and 0.30; a bell curve would add 8 % for ten
    times the places, and the tail has been heavier than that). (b) With 218 senders and forty
    writes the typical field is 0.046 (0.069 root(98 / 218)), the worst of 2000 places is between
    0.27 and 0.36 with none past 0.4, and the weakest target is over 0.5."""
    w, full = 0.01, 0.4 / 0.6
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    def run(edge, nw, places, seed):
        g_ = np.linspace(0, 1, edge)
        S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
        N = len(S)
        rng = np.random.default_rng(seed)
        T = 0.25 + 0.5 * rng.random((nw, 3))
        pts = 0.25 + 0.5 * rng.random((int(places * 1.15) + 50, 3))
        pts = pts[np.min(np.linalg.norm(pts[:, None, :] - T[None], axis=2), axis=1) > 5 * w][:places]
        P = np.concatenate([T, pts])
        dT = np.linalg.norm(T[:, None, :] - S[None], axis=2)
        tk = 2.0 + 0.01 * np.arange(nw)
        base = (tk[:, None] - dT).reshape(-1)
        dTf = dT.reshape(-1)
        top, sq = np.zeros(len(P)), []
        for p in range(len(P)):
            dp = np.tile(np.linalg.norm(P[p][None] - S, axis=1), nw)
            arr, amp = base + dp, dTf / dp
            t_ = np.arange(arr.min() - 3 * w, arr.max() + 3 * w, w / 5)
            for i0 in range(0, len(t_), 400):
                v = np.sum(amp[None] * shape((t_[i0:i0 + 400, None] - arr[None]) / w), axis=1)
                top[p] = max(top[p], v.max())
                if nw <= p < nw + 50:
                    sq.append(v)
        top *= full / N
        a, b = top[:nw], top[nw:]
        q = np.quantile(b, [0.5, 0.9, 0.99, 0.999])
        print(f"   {N:3d}       {nw:2d}       {len(b):5d}    {seed:3d}   {a.min():.3f}                 {b.max():.3f}    {int((b >= 0.4).sum()):3d}        {int((b >= 0.36).sum()):3d}         {q[0]:.3f}, {q[1]:.3f}, {q[2]:.3f}, {q[3]:.3f}                                  {full / N * np.sqrt(np.mean(np.concatenate(sq) ** 2)):.4f}", flush=True)
    print("senders   writes   places   set   weakest target   worst place   past 0.4   past 0.36   largest lowering: half the places below, 9 in 10, 99 in 100, 999 in 1000   typical field")
    if part in (None, "a"):
        for seed in (128, 7):
            run(5, 20, 20000, seed)
    if part in (None, "b"):
        for seed in (128, 7):
            run(7, 40, 2000, seed)
    if part in (None, "c"):
        # Added after (b): the typical field with 218 senders was 0.054 and 0.055, not the 0.046 predicted. The law is
        # measured directly: the typical field at 300 places for 26, 98, 218, 386 and 602 senders, forty writes, and
        # fitted with (typical)^2 = a / senders + b: a part that falls with the senders and a part that does not.
        print("senders   typical field at 300 places (two sets)   its square times the senders")
        rows = []
        for edge in (3, 5, 7, 9, 11):
            g_ = np.linspace(0, 1, edge)
            S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
            N, vals = len(S), []
            for seed in (128, 7):
                rng = np.random.default_rng(seed)
                T = 0.25 + 0.5 * rng.random((40, 3))
                pts = 0.25 + 0.5 * rng.random((300, 3))
                dT = np.linalg.norm(T[:, None, :] - S[None], axis=2)
                base, dTf = (2.0 + 0.01 * np.arange(40)[:, None] - dT).reshape(-1), dT.reshape(-1)
                acc, cnt = 0.0, 0
                for p in range(300):
                    dp = np.tile(np.linalg.norm(pts[p][None] - S, axis=1), 40)
                    arr, amp = base + dp, dTf / dp
                    t_ = np.arange(arr.min() - 3 * w, arr.max() + 3 * w, w)       # one sample a pulse length is enough for the mean square
                    for i0 in range(0, len(t_), 100):
                        v = np.sum(amp[None] * shape((t_[i0:i0 + 100, None] - arr[None]) / w), axis=1)
                        acc += np.sum(v * v); cnt += len(v)
                vals.append(full / N * np.sqrt(acc / cnt))
            rows.append((N, np.mean(vals)))
            print(f"   {N:3d}       {vals[0]:.4f}, {vals[1]:.4f}                          {np.mean(vals) ** 2 * N:.4f}", flush=True)
        n_, v_ = np.array([r[0] for r in rows], float), np.array([r[1] for r in rows])
        a_, b_ = np.polyfit(1 / n_, v_ ** 2, 1)
        print(f"fit (typical)^2 = a / senders + b: a = {a_:.4f}, b = {b_:.6f} (the part that does not fall: typical {np.sqrt(max(b_, 0)):.4f}); the fit gives " + ", ".join(f"{np.sqrt(a_ / x + b_):.4f}" for x in n_))
    if part in (None, "d"):
        # Added after (c), which gave (typical)^2 = 0.359 / senders + 0.00148. Explanation offered for the part that does
        # not fall: it is the field of a whole sending surface, the shells that run in toward each target and out again
        # and pass every place; a shell's height at the distance r from its target is about (pulse length / r) of the
        # top, and the number of shells over a place at one time goes as writes x pulse length, so b goes as writes x
        # (pulse length)^3. The falling part is the pulses in flight, a as writes x pulse length. Predicted before this
        # run, for pulses half as long (and the writes half as far apart in time), forty writes: a = 0.18, b = 0.000185;
        # typical field 0.045 with 98 senders, 0.032 with 218 and 0.022 with 602.
        w2 = w / 2
        print("pulses half as long: senders   typical field at 300 places (two sets)")
        rows = []
        for edge in (5, 7, 11):
            g_ = np.linspace(0, 1, edge)
            S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
            N, vals = len(S), []
            for seed in (128, 7):
                rng = np.random.default_rng(seed)
                T = 0.25 + 0.5 * rng.random((40, 3))
                pts = 0.25 + 0.5 * rng.random((300, 3))
                dT = np.linalg.norm(T[:, None, :] - S[None], axis=2)
                base, dTf = (2.0 + w2 * np.arange(40)[:, None] - dT).reshape(-1), dT.reshape(-1)
                acc, cnt = 0.0, 0
                for p in range(300):
                    dp = np.tile(np.linalg.norm(pts[p][None] - S, axis=1), 40)
                    arr, amp = base + dp, dTf / dp
                    t_ = np.arange(arr.min() - 3 * w2, arr.max() + 3 * w2, w2)
                    for i0 in range(0, len(t_), 100):
                        v = np.sum(amp[None] * shape((t_[i0:i0 + 100, None] - arr[None]) / w2), axis=1)
                        acc += np.sum(v * v); cnt += len(v)
                vals.append(full / N * np.sqrt(acc / cnt))
            rows.append((N, np.mean(vals)))
            print(f"                        {N:3d}       {vals[0]:.4f}, {vals[1]:.4f}", flush=True)
        n_, v_ = np.array([r[0] for r in rows], float), np.array([r[1] for r in rows])
        a_, b_ = np.polyfit(1 / n_, v_ ** 2, 1)
        print(f"fit: a = {a_:.4f}, b = {b_:.6f}")


def reading_again(seeds=(129, 8)):
    """H129: the cure for misreads. H123 and H127 read 37 to 40 of 40 cells right in a stream; the
    grains were never disturbed, so the faults are in the hearing: other grains' answers arriving
    on top of a cell's own. Which answers coincide depends on the order of the reads. Claim: a
    misread does not belong to the cell but to the order, so reading the block three times in
    three different orders and taking the majority cures it; so does spacing the reads further
    apart. Forty cells and some 86 other points, magnetic grains, strength 0.2, shape listener, as
    in H127; two patterns in each set: random bits, and the empty block (the hardest in H127).
    Predictions, written before the run. Single streams one pulse length apart read 37 to 40 of 40.
    The majority of three orders reads 40 of 40 in all four cases. Reads four pulse lengths apart
    read 40 of 40; two apart at least 39."""
    g_ = np.linspace(0, 1, 5)
    S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
    N, w, width = len(S), 0.01, 10.0
    scale, dt, rec = width / w, 0.05, 10
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    d45 = np.array([np.sin(np.pi / 4), 0.0, -np.cos(np.pi / 4)])
    off = np.linspace(-3 * w, 4 * w, 71)
    def follow(E, up, tt):
        m = np.where(up[:, None], 1.0, -1.0) * np.tile([1e-3, 0.0, 1.0], (len(up), 1)) / np.sqrt(1 + 1e-6)
        def rhs(m_, tau):
            x = (tau - 60.0) / scale / (w / 5)
            i = int(np.clip(np.floor(x), 0, len(tt) - 2))
            f = min(max(x - i, 0.0), 1.0)
            e = (1 - f) * E[:, i] + f * E[:, i + 1] if x >= 0 else 0.0 * E[:, 0]
            h = 0.3 * min(tau / 50.0, 1.0) * d45[None] + np.stack([0 * m_[:, 2], 0 * m_[:, 2], (1 - e) * m_[:, 2]], axis=1)
            mxh = np.cross(m_, h)
            return -(mxh + 0.1 * np.cross(m_, mxh)) / 1.01
        out, rest = [], None
        for k in range(int((60.0 + (tt[-1] - tt[0]) * scale + 100.0) / dt)):
            tau = k * dt
            if tau >= 60.0 and rest is None:
                rest = m[:, 2] ** 2
            if rest is not None and k % rec == 0:
                out.append(m[:, 2] ** 2 - rest)
            k1 = rhs(m, tau); k2 = rhs(m + dt / 2 * k1, tau + dt / 2); k3 = rhs(m + dt / 2 * k2, tau + dt / 2); k4 = rhs(m + dt * k3, tau + dt)
            m = m + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            m /= np.linalg.norm(m, axis=1)[:, None]
        s = np.array(out).T
        return m[:, 2], s, tt[0] + dt * rec * np.arange(s.shape[1]) / scale
    tt0 = np.arange(0.9, 3.6, w / 5)
    _, s, ts = follow(np.tile(0.2 * shape((tt0 - 2.0) / w), (2, 1)), np.array([True, False]), tt0)
    tmpl, tdn = np.interp(2.0 + off, ts, s[0]), np.interp(2.0 + off, ts, s[1])
    X = np.stack([tmpl, np.ones(len(off)), off / w], axis=1)
    line = 0.5 * (1 + float(np.linalg.lstsq(X, tdn, rcond=None)[0][0]))
    print("set   pattern      three orders, one pulse length apart: right in each; by the majority; by the mean share; cells misread in more than one order   two pulse lengths apart   four apart   grains changed by any reading")
    for seed in seeds:
        rng = np.random.default_rng(seed)
        T = 0.25 + 0.5 * rng.random((40, 3))
        pts = 0.25 + 0.5 * rng.random((100, 3))
        pts = pts[np.min(np.linalg.norm(pts[:, None, :] - T[None], axis=2), axis=1) > 5 * w]
        P = np.concatenate([T, pts])
        dP = np.linalg.norm(P[:, None, :] - S[None], axis=2)
        rnd = rng.integers(0, 2, 40).astype(bool)
        orders = [np.arange(40), rng.permutation(40), rng.permutation(40)]
        def read(up, order, spacing):
            tk = np.zeros(40)
            tk[order] = 2.0 + spacing * w * np.arange(40)             # the moment of each cell
            tt = np.arange(0.9, 3.2 + spacing * w * 40, w / 5)
            arr = ((tk[:, None] - dP[:40])[None] + dP[:, None, :]).reshape(len(P), -1)
            amp = (dP[:40][None] / dP[:, None, :]).reshape(len(P), -1)
            E = np.zeros((len(P), len(tt)))
            for p in range(len(P)):
                for i0 in range(0, len(tt), 300):
                    E[p, i0:i0 + 300] = np.sum(amp[p][None] * shape((tt[i0:i0 + 300, None] - arr[p][None]) / w), axis=1)
            mz, s, ts = follow(E * 0.2 / N, up, tt)
            share = np.zeros(40)
            for k in range(40):
                taus = tk[k] + off
                tot = np.zeros(len(off))
                for p in range(len(P)):
                    tot += np.sum(np.interp(taus[:, None] + dP[k][None] - dP[p][None], ts, s[p], left=0.0, right=0.0) / dP[p][None], axis=1)
                share[k] = np.linalg.lstsq(X, tot / np.sum(1 / dP[k]), rcond=None)[0][0]
            return share, int(((mz > 0) != up).sum())
        for name, bits in (("random bits", rnd), ("empty block", np.zeros(40, bool))):
            up = np.concatenate([~bits, np.ones(len(pts), bool)])
            sh, changed = [], 0
            for o in orders:
                a, c = read(up, o, 1.0)
                sh.append(a); changed += c
            sh = np.array(sh)
            ok = (sh > line) == ~bits[None]
            maj = (np.sum(sh > line, axis=0) >= 2) == ~bits
            mean = (sh.mean(axis=0) > line) == ~bits
            a2, c2 = read(up, orders[0], 2.0)
            a4, c4 = read(up, orders[0], 4.0)
            print(f"{seed:3d}   {name}   {int(ok[0].sum())}, {int(ok[1].sum())}, {int(ok[2].sum())};  {int(maj.sum())} of 40;  {int(mean.sum())} of 40;  {int((np.sum(~ok, axis=0) >= 2).sum())}                 {int(((a2 > line) == ~bits).sum())} of 40      {int(((a4 > line) == ~bits).sum())} of 40      {changed + c2 + c4}", flush=True)


def listener_who_knows(seeds=(129, 8)):
    """H132: a listener who knows what was sent. In H123 a cell's answer in the stream came out 0.2 to
    2.2 times its quiet answer, because the passing pulses change the strain at the cell's moment
    and the grain's answer is not proportional to the strain; the line halfway between quiet answers
    then misreads one to three cells in forty (H127, H129). But the reader sent the stream and
    knows the block, so it can work out the strain's whole course at each cell, and from the
    grain's equation of motion what an up grain and what a down grain at that cell would answer.
    The heard signal less the down answer is then fitted with the difference of the two (plus a
    level and a slope): 1 means up, 0 means down, the line at one half. Same sets, patterns and
    orders as H129, single streams one pulse length apart.
    Predictions, written before the run. The plain shape listener reads as in H129 (39, 40, 38;
    38, 40, 38; 37, 39, 39; 40, 39, 37). The listener who knows reads 40 of 40 in at least eleven
    of the twelve streams and never under 39, and its shares lie within 0.3 of 0 and of 1."""
    g_ = np.linspace(0, 1, 5)
    S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
    N, w, width = len(S), 0.01, 10.0
    scale, dt, rec = width / w, 0.05, 10
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    d45 = np.array([np.sin(np.pi / 4), 0.0, -np.cos(np.pi / 4)])
    off = np.linspace(-3 * w, 4 * w, 71)
    def follow(E, up, tt):
        m = np.where(up[:, None], 1.0, -1.0) * np.tile([1e-3, 0.0, 1.0], (len(up), 1)) / np.sqrt(1 + 1e-6)
        def rhs(m_, tau):
            x = (tau - 60.0) / scale / (w / 5)
            i = int(np.clip(np.floor(x), 0, len(tt) - 2))
            f = min(max(x - i, 0.0), 1.0)
            e = (1 - f) * E[:, i] + f * E[:, i + 1] if x >= 0 else 0.0 * E[:, 0]
            h = 0.3 * min(tau / 50.0, 1.0) * d45[None] + np.stack([0 * m_[:, 2], 0 * m_[:, 2], (1 - e) * m_[:, 2]], axis=1)
            mxh = np.cross(m_, h)
            return -(mxh + 0.1 * np.cross(m_, mxh)) / 1.01
        out, rest = [], None
        for k in range(int((60.0 + (tt[-1] - tt[0]) * scale + 100.0) / dt)):
            tau = k * dt
            if tau >= 60.0 and rest is None:
                rest = m[:, 2] ** 2
            if rest is not None and k % rec == 0:
                out.append(m[:, 2] ** 2 - rest)
            k1 = rhs(m, tau); k2 = rhs(m + dt / 2 * k1, tau + dt / 2); k3 = rhs(m + dt / 2 * k2, tau + dt / 2); k4 = rhs(m + dt * k3, tau + dt)
            m = m + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            m /= np.linalg.norm(m, axis=1)[:, None]
        s = np.array(out).T
        return m[:, 2], s, tt[0] + dt * rec * np.arange(s.shape[1]) / scale
    tt0 = np.arange(0.9, 3.6, w / 5)
    _, s, ts = follow(np.tile(0.2 * shape((tt0 - 2.0) / w), (2, 1)), np.array([True, False]), tt0)
    tmpl, tdn = np.interp(2.0 + off, ts, s[0]), np.interp(2.0 + off, ts, s[1])
    X = np.stack([tmpl, np.ones(len(off)), off / w], axis=1)
    line = 0.5 * (1 + float(np.linalg.lstsq(X, tdn, rcond=None)[0][0]))
    print("set   pattern      three orders, one pulse length apart: right by the plain shape listener; right by the listener who knows; its shares for down cells (lowest, highest); for up cells (lowest, highest)")
    for seed in seeds:
        rng = np.random.default_rng(seed)
        T = 0.25 + 0.5 * rng.random((40, 3))
        pts = 0.25 + 0.5 * rng.random((100, 3))
        pts = pts[np.min(np.linalg.norm(pts[:, None, :] - T[None], axis=2), axis=1) > 5 * w]
        P = np.concatenate([T, pts])
        dP = np.linalg.norm(P[:, None, :] - S[None], axis=2)
        rnd = rng.integers(0, 2, 40).astype(bool)
        orders = [np.arange(40), rng.permutation(40), rng.permutation(40)]
        def read(up, order, spacing):
            tk = np.zeros(40)
            tk[order] = 2.0 + spacing * w * np.arange(40)             # the moment of each cell
            tt = np.arange(0.9, 3.2 + spacing * w * 40, w / 5)
            arr = ((tk[:, None] - dP[:40])[None] + dP[:, None, :]).reshape(len(P), -1)
            amp = (dP[:40][None] / dP[:, None, :]).reshape(len(P), -1)
            E = np.zeros((len(P), len(tt)))
            for p in range(len(P)):
                for i0 in range(0, len(tt), 300):
                    E[p, i0:i0 + 300] = np.sum(amp[p][None] * shape((tt[i0:i0 + 300, None] - arr[p][None]) / w), axis=1)
            mz, s, ts = follow(E * 0.2 / N, up, tt)
            ones = np.ones(len(up), bool)
            _, s_u, _ = follow(E * 0.2 / N, ones, tt)                 # what each cell's grain would answer if up
            dn = ones.copy(); dn[:40] = False
            _, s_d, _ = follow(E * 0.2 / N, dn, tt)                   # and if down
            share, know = np.zeros(40), np.zeros(40)
            for k in range(40):
                taus = tk[k] + off
                tot = np.zeros(len(off))
                for p in range(len(P)):
                    tot += np.sum(np.interp(taus[:, None] + dP[k][None] - dP[p][None], ts, s[p], left=0.0, right=0.0) / dP[p][None], axis=1)
                heard = tot / np.sum(1 / dP[k])
                share[k] = np.linalg.lstsq(X, heard, rcond=None)[0][0]
                u_k, d_k = np.interp(taus, ts, s_u[k]), np.interp(taus, ts, s_d[k])
                Xk = np.stack([u_k - d_k, np.ones(len(off)), off / w], axis=1)
                know[k] = np.linalg.lstsq(Xk, heard - d_k, rcond=None)[0][0]
            return share, know
        for name, bits in (("random bits", rnd), ("empty block", np.zeros(40, bool))):
            up = np.concatenate([~bits, np.ones(len(pts), bool)])
            txt, lo_d, hi_d, lo_u, hi_u = [], 9.0, -9.0, 9.0, -9.0
            for o in orders:
                a, kn = read(up, o, 1.0)
                txt.append(f"{int(((a > line) == ~bits).sum())} / {int(((kn > 0.5) == ~bits).sum())}")
                if bits.any():
                    lo_d, hi_d = min(lo_d, kn[bits].min()), max(hi_d, kn[bits].max())
                lo_u, hi_u = min(lo_u, kn[~bits].min()), max(hi_u, kn[~bits].max())
            print(f"{seed:3d}   {name}   plain / knowing: " + ",  ".join(txt) + (f";   down cells {lo_d:+.2f} to {hi_d:+.2f}" if bits.any() else ";   no down cells") + f";   up cells {lo_u:+.2f} to {hi_u:+.2f}", flush=True)


def sound_needed():
    """H130 (an estimate, not a test): how strong the sound must be. H120 named this the weak point
    and guessed 100 MPa. The strain's effect on a grain's hold is (3/2) lambda sigma against the
    hold K = B_k M_s / (2 mu_0) (lambda the magnetostriction, sigma the stress, B_k the anisotropy
    field, M_s the magnetisation in tesla), and the stream asks for 0.667 of K where the pulses
    meet (H121): sigma = 0.667 K / (1.5 lambda). B_k is a choice of grain (shape, alloy); it also
    sets the grain's time unit 1 / (gamma B_k), so the pulse length, the cell and the stress go
    together. Values looked up (29 Nov 2026): Terfenol-D lambda 800 to 1200 parts in a million,
    speed of sound 1640 to 1940 m/s, modulus 25 to 35 GPa (maker's data sheet, by a copy);
    Galfenol 200 to 250 parts in a million as cast, 400 as crystal, M_s 1.7 T. From memory, not
    looked up: Terfenol-D's density 9250 kg/m^3 (with 1800 m/s it gives the modulus 30 GPa, inside
    the sheet's range) and M_s 1.0 T; Galfenol's density 7800 and speed of sound 2800 m/s.
    Written before the run (our arithmetic by hand): Terfenol-D at B_k = 0.1 T needs 10 to 30 MPa
    where the pulses meet and 1 to 100 pJ a write; Galfenol 5 to 10 times the stress.
    The block is that of H115 to H129: a hundred pulse lengths across, 98 senders, a target about
    60 pulse lengths from a sender, pulses 10 time units wide, twenty writes in flight (H128)."""
    from scipy import constants as C
    gam = C.physical_constants["electron gyromag. ratio"][0]
    N, in_flight = 98, 20
    print("material     B_k (T)   hold K (J/m^3)   stress where the pulses meet (MPa)   strain   from one sender there (MPa)   pulse (ns)   pulse length (um)   cell (um)   block (um)   energy a write (pJ)   writes a second   steady field (T)   grain that stands heat (nm)")
    for name, lam, Ms, rho, c in (("Terfenol-D", 1000e-6, 1.0, 9250.0, 1800.0), ("Galfenol  ", 250e-6, 1.7, 7800.0, 2800.0)):
        for Bk in (0.1, 0.03, 0.01):
            K = Bk * Ms / (2 * C.mu_0)
            sig = (0.4 / 0.6) * K / (1.5 * lam)
            tau = 10 / (gam * Bk)                                     # the pulse's width in seconds
            Lp = c * tau                                              # its length
            r = 60 * Lp
            energy = 4 * np.pi * r * r * sig ** 2 * 2.41 * tau / (N * rho * c)   # 98 round pulses, each sig / 98 at the target; 2.41 = time sum of the shape's square in widths
            cross = 120 * tau                                         # the time a write's pulses are in the block (1.2 block sides)
            side = (40.4 * C.k * 300.0 * 553 / 40.4 / (0.1331 * 2 * K)) ** (1 / 3)   # the grain with hump / kT = 553, the safe grain of H125
            print(f"{name}   {Bk:5.2f}     {K:8.0f}         {sig / 1e6:7.2f}                              {sig / (rho * c * c):.1e}   {sig / N / 1e6:.3f}                        {tau * 1e9:6.2f}       {Lp * 1e6:6.2f}              {Lp / 2 * 1e6:5.2f}       {100 * Lp * 1e6:6.0f}       {energy * 1e12:8.2f}              {in_flight / cross:.1e}           {0.3 * Bk:.3f}             {side * 1e9:.0f}", flush=True)


def lasting_stream_many_places(seeds=(131, 9), places=5000, spacings=(6.0, 3.0)):
    """H131: the lasting stream against many places. H130's 290 million writes a second took
    "twenty in flight" from bursts of twenty (H128); in a lasting stream the number in flight is
    the time a write's pulses spend in the block (about 1.2 block sides, 120 pulse lengths) over
    the time between writes, so twenty in flight is a write every 6 pulse lengths and forty a write
    every 3 (the lasting stream of H115). A lasting stream keeps every place under the field for
    longer than a burst does, so its worst place should be worse. 98 senders, 160 writes, 5000
    other places, two sets; the field is built by laying each pulse onto the time grid, checked
    against the plain sum at the first places.
    Predictions, written before the run. A write every 6 pulse lengths: typical field 0.050 to
    0.054 (as a burst of twenty), the worst of 5000 places between 0.34 and 0.39 with none past
    0.4, the weakest target at least 0.5. A write every 3: 1 to 6 places in a thousand past 0.4
    (a burst of forty gave 0 and 1.5; the stream lasts longer), the weakest target under 0.45."""
    g_ = np.linspace(0, 1, 5)
    S = np.array([[x_, y_, z_] for x_ in g_ for y_ in g_ for z_ in g_ if min(x_, y_, z_) == 0 or max(x_, y_, z_) == 1], float)
    N, w, full, nw = len(S), 0.01, 0.4 / 0.6, 160
    shape = lambda x: (x + 1) * np.exp(-(x + 1) ** 2 / 2) * np.exp(0.5)
    dtg = w / 5
    k_ = np.arange(48)                                               # a pulse is laid on 48 grid points, from 6 widths before its moment to 3.6 after
    print("a write every (pulse lengths)   set   weakest target   worst of the places   past 0.4 (of the places kept: 5000 asked, some 4100 left, H169)   past 0.36   largest lowering: half below, 9 in 10, 99 in 100, 999 in 1000   typical field   laid-on field against the plain sum (largest difference)")
    # Second part (spacings 5, 4, 3 with four further sets), added after the first: where is the edge, and how often is a
    # target lost? Predicted before it: a write every 5 and every 4 pulse lengths: no place of 5000 past 0.4 and no target
    # under 0.4, in four sets each; every 3: 1 to 4 targets of 640 lost in four further sets, no place past 0.4.
    for spacing in spacings:
        for seed in seeds:
            rng = np.random.default_rng(seed)
            T = 0.25 + 0.5 * rng.random((nw, 3))
            pts = 0.25 + 0.5 * rng.random((int(places * 1.5) + 50, 3))
            pts = pts[np.min(np.linalg.norm(pts[:, None, :] - T[None], axis=2), axis=1) > 5 * w][:places]
            P = np.concatenate([T, pts])
            dT = np.linalg.norm(T[:, None, :] - S[None], axis=2)
            base, dTf = (2.0 + spacing * w * np.arange(nw)[:, None] - dT).reshape(-1), dT.reshape(-1)
            t0 = base.min() - 1.0
            n_t = int((base.max() + 3.0 - t0) / dtg)
            top, acc, cnt, worst_diff = np.zeros(len(P)), 0.0, 0, 0.0
            for p in range(len(P)):
                dp = np.tile(np.linalg.norm(P[p][None] - S, axis=1), nw)
                arr, amp = base + dp, dTf / dp
                i0 = np.floor((arr - 6 * w - t0) / dtg).astype(int)
                idx = i0[:, None] + k_[None]
                v = amp[:, None] * shape((t0 + idx * dtg - arr[:, None]) / w)
                f = np.bincount(idx.ravel(), weights=v.ravel(), minlength=n_t)
                top[p] = f.max()
                if nw <= p < nw + 300:
                    lo, hi = int((arr.min() - t0) / dtg), int((arr.max() - t0) / dtg)
                    acc += np.sum(f[lo:hi] ** 2); cnt += hi - lo
                if nw <= p < nw + 3:
                    j = np.argsort(f)[-200:]
                    plain = np.array([np.sum(amp * shape((t0 + jj * dtg - arr) / w)) for jj in j])
                    worst_diff = max(worst_diff, float(np.max(np.abs(plain - f[j]))))
            top *= full / N
            a, b = top[:nw], top[nw:]
            q = np.quantile(b, [0.5, 0.9, 0.99, 0.999])
            print(f"   {spacing:.0f}                            {seed:3d}   {a.min():.3f} ({int((a < 0.4).sum())} under 0.4)            {b.max():.3f}                 {int((b >= 0.4).sum()):3d}                  {int((b >= 0.36).sum()):3d}         {q[0]:.3f}, {q[1]:.3f}, {q[2]:.3f}, {q[3]:.3f}                         {full / N * np.sqrt(acc / cnt):.4f}          {worst_diff * full / N:.1e}", flush=True)


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "masses":
        masses()
    elif arg == "population":
        population()
    elif arg == "correlation":
        correlation()
    elif arg == "darwin":
        darwin()
    elif arg == "scaling":
        scaling()
    elif arg == "lamb":
        lamb()
    elif arg == "stop":
        stop()
    elif arg in ("timing", "kick", "spin_turn", "zeno", "echo", "zeno_atom", "landau_zener", "anti_zeno", "rydberg",
                 "echo_diffusion", "zeno_tunnel", "fermi_ulam", "refraction",
                 "front", "slow_light", "kramers_kronig", "bragg", "faraday", "harmonics",
                 "orbit_timing", "zeno_leak", "ddmu_study", "anti_zeno_weak",
                 "massive_light", "vacuum_light", "resampling",
                 "light_on_light", "disorder", "mass_ramp", "freed_energy", "bloch", "resampling_scaling",
                 "zitter", "dirac_budget", "mass_numerology", "chirality", "yukawa", "parked_energy", "kink", "pair_creation", "wave_virial", "koide", "proton_radius", "nambu_all",
                 "dead_or_alive", "breather_clock", "zeno_leak_fine", "mass_free",
                 "same_energy_same_period", "collision_lines", "what_sets_distance", "metals", "freed_ensemble", "critical_charge", "twin_clocks", "bound_line", "gap_threshold",
                 "kink_diffusion", "kink_diffusion_fine", "plate_sync", "spins_in_step", "in_step_shines", "freed_scaling", "transmon",
                 "shapiro", "bell", "far_apart", "jump_is_a_swing", "pulses_in_step",
                 "pairing_gap", "pairs_on_a_ring", "grover", "ghz", "two_turns", "aharonov_bohm", "casimir",
                 "qubit_limits", "two_alike", "plate_memory", "atom_and_field", "localisation_length",
                 "hall_plateau", "condensation", "delay_line_memory", "plate_channels", "pass_through", "two_junctions",
                 "coincidence_memory", "focus_by_timing", "read_by_focus",
                 "read_by_peak", "few_cables", "isotope_effect",
                 "anomalous_moment", "block_3d", "waves_in_metal", "one_cable_echoes",
                 "matched_walls", "drain_the_pool", "funnel",
                 "plate_memory_demo", "plate_memory_limits", "two_state_element",
                 "stretched_pulses", "critical_field", "writes_in_a_stream",
                 "stream_with_more_cables", "one_signed_pulses", "wake_in_a_block",
                 "stream_in_a_block", "stream_with_many_senders", "senders_like_an_array",
                 "echoes_in_the_stream", "plate_threshold_share", "reading_in_a_stream",
                 "magnet_as_the_element", "sound_and_a_bias_field", "grains_in_the_stream",
                 "adiabatic_coefficient", "reading_the_grains",
                 "push_without_pull", "grains_and_heat", "cells_of_many_grains",
                 "whole_chain_with_grains", "strays_by_senders_and_places",
                 "reading_again", "sound_needed", "lasting_stream_many_places",
                 "listener_who_knows", "reduced_mass_first", "lag_of_the_cloud",
                 "second_order_whole", "lag_denominators", "tritium_ion_foretold",
                 "tritium_ladder_finer_curve", "unequal_nuclei", "unlike_standing_part",
                 "ladders_against_the_line", "ladders_finer_curve", "ladders_other_cut",
                 "ladders_tighter_cut", "unlike_denominators", "standing_part_fault",
                 "unlike_up_the_ladder", "standing_denominator", "standing_part_same_space",
                 "unlike_muonic_foretold", "two_curves_together", "odd_curve_own_term",
                 "two_curves_up_the_ladder", "two_curves_other_limit", "other_odd_states_moving",
                 "two_curves_dt", "third_curve_first_look", "whole_at_once",
                 "whole_other_settings", "mass_ladder", "like_remainders",
                 "like_remainders_other_settings", "first_order_stage", "stiffness_from_the_grains", "size_of_the_spot", "spot_in_the_stream", "burst_from_a_turning_grain", "burst_parts", "reading_close_cells", "older_reads_as_it_comes", "noise_in_the_listening", "thermal_noise_of_the_block", "unlike_grains_against_the_heat", "sensor_noise_against_heat", "more_listeners", "how_well_the_listener_knows", "grains_of_one_clump", "writing_and_reading_together", "burst_from_a_clump", "clump_turning_times", "long_pull_in_the_lasting_stream", "uneven_cells_and_the_timing", "lasting_stream_thousands_of_writes"):
        globals()[arg]()
    elif arg == "jumps":
        jumps()
    elif arg == "shorten":
        shorten()
    elif arg == "squeeze":
        squeeze()
    elif arg == "lightwhip":
        light_whip()
    elif arg == "whip":
        whip()
    elif arg == "shock":
        shock()
    elif arg == "transport":
        transport()
    elif arg == "ring":
        small = "quick" in sys.argv
        for two in (False, True):
            ring(rings=200 if small else 2000, events=4000 if small else 40000, two_masses=two)
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
