import numpy as np

class OscillationProbability:
    def __init__(
        self,
        theta12_deg:float,
        theta13_deg:float,
        theta23_deg:float,
        delta_m21_sq_ev2:float,
        delta_m31_sq_ev2:float,
        delta_cp_deg:float,
        mass_ordering:str = "normal"
    ):
        self.theta12 = np.radians(theta12_deg)
        self.theta13 = np.radians(theta13_deg)
        self.theta23 = np.radians(theta23_deg)

        self.delta_m21_sq_ev2 = delta_m21_sq_ev2
        self.delta_m31_sq_ev2 = delta_m31_sq_ev2
        self.delta_cp = np.radians(delta_cp_deg)
        self.mass_ordering = mass_ordering

        self.masses_sq = np.array([
            0,
            self.delta_m21_sq_ev2,
            self.delta_m31_sq_ev2
        ])

        self.U = self.pmns_matrix()

    def pmns_matrix(self):
        """Construct the PMNS mixing matrix."""

        c12, c13, c23 = np.cos([
            self.theta12,
            self.theta13,
            self.theta23
        ])

        s12, s13, s23 = np.sin([
            self.theta12,
            self.theta13,
            self.theta23
        ])

        d = self.delta_cp

        return np.array([
            [
                c12*c13,
                s12*c13,
                s13*np.exp(-1j*d)
            ],
            [
                -s12*c23-c12*s23*s13*np.exp(1j*d),
                c12*c23-s12*s23*s13*np.exp(1j*d),
                s23*c13
            ],
            [
                s12*s23-c12*c23*s13*np.exp(1j*d),
                -c12*s23-s12*c23*s13*np.exp(1j*d),
                c23*c13
            ]
        ])

    def probability(self, alpha, beta, E, L=295,
                    antineutrino=False):
        """
        Calculate the vacuum oscillation probability.

        alpha: initial flavour index
        beta: final flavour index
        E: neutrino energy (GeV)
        L: baseline (km)
        antineutrino: whether to use antineutrinos
        """

        matrix = self.U.conj() if antineutrino else self.U

        E = np.asarray(E, dtype=float)
        amplitude = np.zeros_like(E, dtype=complex)

        for i in range(3):
            amplitude += (
                matrix[beta, i]
                * matrix[alpha, i].conj()
                * np.exp(
                    -2j * 1.267 * self.masses_sq[i] * L / E
                )
            )

        return np.abs(amplitude)**2
    