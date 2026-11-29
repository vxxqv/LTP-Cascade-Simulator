import argparse
from pathlib import Path

ltp_script = """
model publication_ltp()
    J1: -> Glu ; v_base_glu
    J2: Glu -> ; k_clear_glu * Glu
    J3: -> Ca ; v_leak_ca + (v_nmda_max * Glu * Depolarization)
    J4: Ca -> ; k_pump_ca * Ca
    J5: 4 Ca + CaM -> Ca_CaM ; k_f_cam * (Ca^4) * CaM - k_r_cam * Ca_CaM
    J6: CaMKII -> active_CaMKII ; k_act * Ca_CaM * CaMKII
    J7: CaMKII -> active_CaMKII ; k_auto * active_CaMKII * CaMKII
    J8: active_CaMKII -> CaMKII ; k_deact * active_CaMKII
    J9: AMPA_int -> AMPA_surf ; k_ins * active_CaMKII * AMPA_int
    J10: AMPA_surf -> AMPA_int ; k_int * AMPA_surf

    Glu = 0.05
    Ca = 0.05
    CaM = 10.0
    Ca_CaM = 0.0
    CaMKII = 25.0
    active_CaMKII = 0.0
    AMPA_int = 15.0
    AMPA_surf = 3.0
    Depolarization = 1.0

    v_base_glu = 0.01
    k_clear_glu = 0.2
    v_leak_ca = 0.025
    v_nmda_max = 0.15
    k_pump_ca = 0.6
    k_f_cam = 0.2
    k_r_cam = 0.1
    k_act = 0.5
    k_auto = 0.08
    k_deact = 0.12
    k_ins = 0.04
    k_int = 0.05

    at (time > 20): Glu = 8.0, Depolarization = 6.0
    at (time > 25): Glu = 0.05, Depolarization = 1.0
end
"""


def simulate():
    import tellurium as te

    r = te.loada(ltp_script)
    r.selections = ['time', 'Glu', 'Ca', 'Ca_CaM', 'active_CaMKII', 'AMPA_surf']
    return r.simulate(0, 120, 2000)


def make_figure(data):
    import matplotlib.pyplot as plt

    t_vec = data[:, 0]
    glu_vec = data[:, 1]
    ca_vec = data[:, 2]
    cacam_vec = data[:, 3]
    camkii_vec = data[:, 4]
    ampa_vec = data[:, 5]

    plt.style.use('seaborn-v0_8-whitegrid')
    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(7, 9), sharex=True)

    ax1.plot(t_vec, glu_vec, color='#d95f02', linewidth=2.5, label=r'Glutamate ($\mu$M)')
    ax1.plot(t_vec, ca_vec, color='#7570b3', linewidth=2.5, label=r'Intracellular $Ca^{2+}$ ($\mu$M)')
    ax1.axvspan(20, 25, color='#e7e7e7', alpha=0.7, linestyle='--', edgecolor='#999999')
    ax1.set_ylabel(r'Concentration ($\mu$M)', fontsize=10, fontweight='bold')
    ax1.legend(loc='upper right', frameon=True, facecolor='white', edgecolor='none')
    ax1.set_title('A: Presynaptic Input & Calcium Influx Kinetics', loc='left', fontsize=11, fontweight='bold')

    ax2.plot(t_vec, cacam_vec, color='#1b9e77', linewidth=2.5, label=r'$Ca^{2+}$-CaM Complex')
    ax2.plot(t_vec, camkii_vec, color='#e7298a', linewidth=2.5, label='Phosphorylated CaMKII')
    ax2.axvspan(20, 25, color='#e7e7e7', alpha=0.7, linestyle='--', edgecolor='#999999')
    ax2.set_ylabel(r'Concentration ($\mu$M)', fontsize=10, fontweight='bold')
    ax2.legend(loc='upper right', frameon=True, facecolor='white', edgecolor='none')
    ax2.set_title('B: Post-Synaptic Kinase Activation Cascade', loc='left', fontsize=11, fontweight='bold')

    ax3.plot(t_vec, ampa_vec, color='#66a61e', linewidth=2.5, label=r'Surface AMPA Receptors ($GluA_1$)')
    ax3.axvspan(20, 25, color='#e7e7e7', alpha=0.7, linestyle='--', edgecolor='#999999')
    ax3.set_xlabel('Time Sequence (Seconds)', fontsize=10, fontweight='bold')
    ax3.set_ylabel('Surface Density Count', fontsize=10, fontweight='bold')
    ax3.legend(loc='upper right', frameon=True, facecolor='white', edgecolor='none')
    ax3.set_title('C: Expression of Long-Term Synaptic Potentiation', loc='left', fontsize=11, fontweight='bold')

    for ax in [ax1, ax2, ax3]:
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.tick_params(labelsize=9)
        ax.text(22.5, ax.get_ylim()[1] * 0.75, 'HFS\nPulse', horizontalalignment='center', verticalalignment='center', color='#555555', fontsize=8, fontweight='bold')

    plt.tight_layout()
    return fig


def main():
    parser = argparse.ArgumentParser(description="Run the bundled LTP simulation.")
    parser.add_argument(
        "--output", type=Path, metavar="PNG",
        help="Save the plot to a .png file without opening a window.",
    )
    args = parser.parse_args()
    if args.output is not None:
        if args.output.suffix.lower() != ".png":
            parser.error("--output must name a .png file")
        import matplotlib

        matplotlib.use("Agg")

    import matplotlib.pyplot as plt

    fig = make_figure(simulate())
    if args.output is None:
        plt.show()
    else:
        fig.savefig(args.output)
        plt.close(fig)


if __name__ == "__main__":
    main()
