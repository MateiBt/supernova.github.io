// js/data/usaaao_nao_2023.js
// Complete 2023 USAAAO National Astronomy Competition (NAO / Second Round)
// 9 Free-Response Problems: Short (P1–P3), Medium (P4–P6), Long (P7–P9) — 240 points total.

export const usaaao_nao_2023 = [
    {
        uniqueId: "p1_usaaao_nao_2023",
        id: "P1",
        competition: "USAAAO",
        year: 2023,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T8",
        moduleName: "Stellar Remnants and General Relativity",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.0 / 10.0",
        title: "White Dwarf Electron Degeneracy Density & Mass–Volume Scaling (Short Q1)",
        description: `<p><span class="nao-points-tag">[Short Q1 · 10 points]</span> White Dwarfs are stars in their last stage of life that are prevented from collapsing only by the electron degeneracy pressure. This pressure is an outward one exerted by the electrons inside the star, which are fermions subject to the Pauli exclusion principle. We can find its value by the following formula, which is derived from the theory of fermion gases:</p>
<p>$$ p_{\\text{electron}} = \\frac{2}{3} u = \\frac{\\hbar^2}{5 m_e}(3\\pi^2)^{2/3} n^{5/3} $$</p>
<p>where \\(n\\) is the number density of electrons in the star. This pressure balances the inward gravitational pressure, which is given by</p>
<p>$$ p_{\\text{grav}} = -\\frac{\\Omega}{3V}, \\qquad \\Omega = -\\frac{3GM^2}{5R} $$</p>
<p>where \\(\\Omega\\) is the total gravitational potential energy of the star.</p>
<p class="nao-subpart"><strong>(a) (8 points)</strong> If the star contains nuclei with atomic number \\(Z\\) and mass number \\(A\\), what is the density of the white dwarf as a function of its total mass \\(M\\), \\(A\\), \\(Z\\), and other fundamental constants?</p>
<p class="nao-subpart"><strong>(b) (2 points)</strong> Find the value of \\(k\\) in the relation \\(M \\propto V^k\\), where \\(V\\) is the volume of the star.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Hydrostatic balance between non-relativistic Fermi electron degeneracy pressure and self-gravity, yielding the inverse white-dwarf mass–radius/volume relation.</p>
<img src="assets/img/figures/usaaao_nao/p1_usaaao_nao_2023_sol.svg" alt="USAAAO NAO 2023 P1 Solution — Non-Relativistic White Dwarf Mass–Radius &amp; Density Scaling" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Equilibrium Density \\(\\rho(M, A, Z)\\)</strong></p>
<p>Each nucleus of mass number \\(A\\) and atomic number \\(Z\\) has mass \\(\\approx A m_p\\) and contributes \\(Z\\) free electrons to maintain charge neutrality. Hence the total number of nuclei is \\(N = \\frac{M}{A m_p}\\), and the electron number density \\(n = \\frac{Z N}{V}\\) is related to the mass density \\(\\rho = \\frac{M}{V}\\) by:</p>
<p>$$ n = \\frac{Z \\rho}{A m_p} $$</p>
<p>For a uniform sphere of volume \\(V = \\frac{4}{3}\\pi R^3 = \\frac{M}{\\rho}\\), the stellar radius is \\(R = \\left(\\frac{3M}{4\\pi\\rho}\\right)^{1/3}\\). Substituting into the gravitational pressure:</p>
<p>$$ p_{\\text{grav}} = -\\frac{\\Omega}{3V} = \\frac{3GM^2}{5R} \\cdot \\frac{1}{4\\pi R^3} = \\frac{3GM^2}{20\\pi R^4} = \\frac{3GM^2}{20\\pi}\\left(\\frac{4\\pi\\rho}{3M}\\right)^{4/3} = \\frac{G}{5}\\left(\\frac{4\\pi}{3}\\right)^{1/3} M^{2/3}\\rho^{4/3} $$</p>
<p>Equating \\(p_{\\text{electron}} = p_{\\text{grav}}\\):</p>
<p>$$ \\frac{\\hbar^2}{5 m_e}(3\\pi^2)^{2/3}\\left(\\frac{Z\\rho}{A m_p}\\right)^{5/3} = \\frac{G}{5}\\left(\\frac{4\\pi}{3}\\right)^{1/3} M^{2/3}\\rho^{4/3} $$</p>
<p>Canceling the factor of \\(\\frac{1}{5}\\) and isolating \\(\\rho^{1/3}\\):</p>
<p>$$ \\rho^{1/3} = \\frac{G m_e}{\\hbar^2} \\frac{(4\\pi/3)^{1/3}}{(3\\pi^2)^{2/3}} M^{2/3} \\left(\\frac{A m_p}{Z}\\right)^{5/3} $$</p>
<p>Cubing both sides (noting \\((3\\pi^2)^2 = 9\\pi^4\\), so \\(\\frac{4\\pi/3}{9\\pi^4} = \\frac{4}{27\\pi^3}\\)):</p>
<p>$$ \\mathbf{\\rho = \\frac{4 G^3 M^2 m_e^3}{27\\pi^3 \\hbar^6}\\left(\\frac{A m_p}{Z}\\right)^5} $$</p>
<p><strong>Part (b): Mass–Volume Scaling Exponent \\(k\\)</strong></p>
<p>From part (a), for fixed composition (\\(A/Z\\)), \\(\\rho \\propto M^2\\). Since \\(\\rho = \\frac{M}{V}\\):</p>
<p>$$ \\frac{M}{V} \\propto M^2 \\implies M \\propto V^{-1} \\implies \\mathbf{k = -1} $$</p>
<p>Thus \\(M V = \\text{constant}\\) (equivalently \\(R \\propto M^{-1/3}\\)): more massive non-relativistic white dwarfs are physically smaller and denser!</p>`
    },
    {
        uniqueId: "p2_usaaao_nao_2023",
        id: "P2",
        competition: "USAAAO",
        year: 2023,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T12",
        moduleName: "Cosmology and the Structure of the Universe",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "5.2 / 10.0",
        title: "Large Magellanic Cloud Redshift & Validity of Hubble's Law (Short Q2)",
        description: `<p><span class="nao-points-tag">[Short Q2 · 10 points]</span> The Large Magellanic Cloud (LMC) is a galaxy with a redshift of \\(z = 8.75 \\times 10^{-4}\\).</p>
<p class="nao-subpart"><strong>(a) (4 points)</strong> What is the radial velocity of the LMC with respect to the Solar System? Is it getting closer or farther from the Solar System?</p>
<p class="nao-subpart"><strong>(b) (4 points)</strong> Hubble's Law is a well-known method of calculating the distance to a galaxy. Using this approach, calculate the distance between the LMC and the Solar System.</p>
<p class="nao-subpart"><strong>(c) (2 points)</strong> Is Hubble's Law a reasonable method to determine the distance to the LMC? Explain your answer.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Low-redshift radial velocity \\(v = cz\\), Hubble flow vs. Local Group peculiar/orbital velocities.</p>
<img src="assets/img/figures/usaaao_nao/p2_usaaao_nao_2023_sol.svg" alt="USAAAO NAO 2023 P2 Solution — Hubble Flow vs. Local Group Peculiar Velocity of the LMC" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Radial Velocity and Direction of Motion</strong></p>
<p>Since \\(z = 8.75 \\times 10^{-4} \\ll 1\\), the non-relativistic Doppler formula gives:</p>
<p>$$ v = cz = (2.998 \\times 10^8\\text{ m/s})(8.75 \\times 10^{-4}) = \\mathbf{2.62 \\times 10^5\\text{ m/s}} = \\mathbf{262\\text{ km/s}} $$</p>
<p>Because the redshift \\(z > 0\\) (wavelengths are shifted toward the red), the LMC is moving <strong>farther away</strong> from the Solar System.</p>
<p><strong>Part (b): Naive Hubble's Law Distance</strong></p>
<p>Applying \\(v = H_0 d\\) with \\(H_0 = 70\\text{ km/s/Mpc}\\):</p>
<p>$$ d = \\frac{v}{H_0} = \\frac{262.3\\text{ km/s}}{70\\text{ km/s/Mpc}} \\approx \\mathbf{3.75\\text{ Mpc}} \\quad (\\mathbf{3.7\\text{ Mpc}}) $$</p>
<p><strong>Part (c): Validity of Hubble's Law for the LMC</strong></p>
<p><strong>No — Hubble's Law is NOT a reasonable method for the LMC.</strong> Hubble's Law only applies on large cosmological scales where the cosmic expansion velocity \\(H_0 d\\) vastly exceeds local peculiar velocities (typically \\(d \\gtrsim 20\\text{–}50\\text{ Mpc}\\)). The LMC is a nearby satellite galaxy gravitationally bound to the Milky Way within the Local Group (true distance \\(\\approx 50\\text{ kpc} = 0.05\\text{ Mpc}\\), nearly 75 times closer than \\(3.7\\text{ Mpc}\\)): its observed \\(262\\text{ km/s}\\) radial velocity is dominated by local gravitational orbital motion and the Sun's galactic rotation rather than cosmological expansion.</p>`
    },
    {
        uniqueId: "p3_usaaao_nao_2023",
        id: "P3",
        competition: "USAAAO",
        year: 2023,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.0 / 10.0",
        title: "Culmination Time of Vega & Equation of Time (Short Q3)",
        description: `<p><span class="nao-points-tag">[Short Q3 · 15 points]</span> <em>Culmination Time</em></p>
<p class="nao-subpart"><strong>(a) (12 points)</strong> In Lubbock, Texas (\\(\\lambda = 101^\\circ 53'\\text{ W}\\), \\(\\phi = 33^\\circ 35'\\text{ N}\\)) on September 22nd, what is the local time of upper culmination of Vega (\\(\\alpha = 18\\text{ hr } 37\\text{ min}\\), \\(\\delta = 38^\\circ 47'\\))? The time zone of Lubbock is CDT, \\(\\text{UTC}-5\\). Assume that the equation of time is \\(6\\text{ min}\\) at the relevant time, in the convention of solar time minus mean time.</p>
<p class="nao-subpart"><strong>(b) (3 points)</strong> Name the two primary factors which contribute to the equation of time, and give a brief one-sentence explanation for why each causes solar time to differ from mean time.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Local Sidereal Time (\\(\\text{LST} = \\alpha + H\\)), apparent vs. mean solar time via the Equation of Time, longitude offset, and civil time-zone conversion.</p>
<img src="assets/img/figures/usaaao_nao/p3_usaaao_nao_2023_sol.svg" alt="USAAAO NAO 2023 P3 Solution — Celestial Sphere at Vega Upper Culmination (Sept 22, Lubbock TX)" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Local Civil Time (CDT) of Vega's Upper Culmination</strong></p>
<p><strong>Step 1 — Local Sidereal Time &amp; Apparent Solar Time:</strong> September 22nd is the autumnal equinox, when the true Sun's right ascension is \\(\\alpha_\\odot = 12^{\\text{h}} 00^{\\text{m}}\\). At Vega's upper culmination, Vega's hour angle is \\(H_{\\text{Vega}} = 0\\), so Local Sidereal Time equals Vega's right ascension:</p>
<p>$$ \\text{LST} = \\alpha_{\\text{Vega}} = 18^{\\text{h}} 37^{\\text{m}} $$</p>
<p>The Sun's hour angle is \\(H_\\odot = \\text{LST} - \\alpha_\\odot = 18^{\\text{h}} 37^{\\text{m}} - 12^{\\text{h}} 00^{\\text{m}} = 6^{\\text{h}} 37^{\\text{m}}\\). Thus Local Apparent Solar Time (LAST) is:</p>
<p>$$ \\text{LAST} = H_\\odot + 12^{\\text{h}} = 18^{\\text{h}} 37^{\\text{m}} $$</p>
<p><strong>Step 2 — Local Mean Solar Time (LMT) via the Equation of Time:</strong> Given \\(\\text{EoT} = \\text{LAST} - \\text{LMT} = +6^{\\text{m}}\\):</p>
<p>$$ \\text{LMT} = \\text{LAST} - \\text{EoT} = 18^{\\text{h}} 37^{\\text{m}} - 0^{\\text{h}} 06^{\\text{m}} = 18^{\\text{h}} 31^{\\text{m}} $$</p>
<p><strong>Step 3 — Convert to UTC and Lubbock Civil Time (CDT = UTC\\(-5\\)):</strong> Lubbock lies West of Greenwich by \\(\\lambda = 101^\\circ 53'\\text{ W} = \\frac{101 + 53/60}{15}\\text{ hr} = 6^{\\text{h}} 47^{\\text{m}} 32^{\\text{s}}\\). Adding West longitude gives UTC (GMT), and subtracting \\(5^{\\text{h}}\\) gives CDT:</p>
<p>$$ t_{\\text{CDT}} = \\text{LMT} + \\lambda_{\\text{W}} - 5^{\\text{h}} = 18^{\\text{h}} 31^{\\text{m}} + 6^{\\text{h}} 47^{\\text{m}} 32^{\\text{s}} - 5^{\\text{h}} = 20^{\\text{h}} 18^{\\text{m}} 32^{\\text{s}} \\approx \\mathbf{20{:}19\\text{ CDT}} \\quad (\\mathbf{8{:}19\\text{ PM}}) $$</p>
<p><strong>Part (b): Two Primary Causes of the Equation of Time</strong></p>
<ol>
<li><strong>Eccentricity of Earth's orbit:</strong> By Kepler's Second Law, Earth's orbital speed varies between perihelion and aphelion, so the true Sun moves at a non-uniform angular speed along the ecliptic relative to the uniformly moving fictitious mean Sun.</li>
<li><strong>Obliquity of the ecliptic (Earth's axial tilt, \\(\\approx 23.4^\\circ\\)):</strong> The true Sun travels along the inclined ecliptic rather than the celestial equator, so even at constant speed along the ecliptic its projected rate of change in right ascension (along the equator) varies over the year.</li>
</ol>`
    },
    {
        uniqueId: "p4_usaaao_nao_2023",
        id: "P4",
        competition: "USAAAO",
        year: 2023,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T6",
        moduleName: "Interstellar Medium and Star Formation",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.5 / 10.0",
        title: "Hyperfine Splitting & Classical Estimate of the 21 cm Hydrogen Line (Medium Q1)",
        description: `<p><span class="nao-points-tag">[Medium Q1 · 20 points]</span> <em>Hyperfine Splitting</em></p>
<p>The \\(21\\text{ cm}\\) spectral line of hydrogen is a result of the interaction between the electron's and proton's quantum mechanical spin (known as hyperfine splitting). The spins can be either aligned or anti-aligned. When a hydrogen atom decays from the higher energy state to the lower energy state, a photon is emitted with energy equal to the energy difference in these two states.</p>
<p>The intrinsic magnetic moment of the electron \\(\\mu_e\\) is approximately equal to the Bohr magneton \\(\\mu_B = \\frac{e\\hbar}{2m_e}\\), and the intrinsic magnetic moment of the proton \\(\\mu_p\\) is roughly \\(2.8\\frac{e\\hbar}{2m_p}\\). Electrons and protons (and any particles with spin \\(\\frac{1}{2}\\)) have permanent magnetic dipole moments \\(\\vec{m}\\) with magnitude equal to the intrinsic magnetic moment.</p>
<p class="nao-subpart"><strong>(a) (5 points)</strong> Consider two classical magnetic dipoles \\(\\vec{m}_1, \\vec{m}_2\\) separated by a displacement \\(\\vec{r} = r\\hat{r}\\). The magnetic field from a perfect magnetic dipole \\(\\vec{m}\\) is</p>
<p>$$ \\vec{B} = \\frac{\\mu_0}{4\\pi}\\frac{3\\hat{r}(\\vec{m} \\cdot \\hat{r}) - \\vec{m}}{r^3} $$</p>
<p>The potential energy of a magnetic dipole in an external magnetic field \\(\\vec{B}\\) (e.g., the field created by the other dipole) is \\(U = -\\vec{m} \\cdot \\vec{B}\\). Using these two formulas together, what is the energy \\(U_{\\text{int}}\\) of the interaction between two magnetic dipoles \\(\\vec{m}_1, \\vec{m}_2\\) separated by \\(\\vec{r} = r\\hat{r}\\)?</p>
<p class="nao-subpart"><strong>(b) (6 points)</strong> In our case, we can assume that \\(r\\) is the Bohr radius \\(a_0\\), and both \\(\\vec{m}_1\\) and \\(\\vec{m}_2\\) are oriented perpendicularly to \\(\\vec{r}\\). What is the interaction energy \\(U_{\\text{int}}\\) between the magnetic moments of the proton and the electron? Write your answer in terms of \\(\\vec{m}_p \\cdot \\vec{m}_e\\).</p>
<p class="nao-subpart"><strong>(c) (2 points)</strong> Which state is the lower energy state: the state where the spins are aligned, or the state where the spins are anti-aligned?</p>
<p class="nao-subpart"><strong>(d) (7 points)</strong> The energy of the photon emitted by the transition between these two states is equal to the energy difference in the two states. What value would you predict for the wavelength of the \\(21\\text{ cm}\\) spectral line? <em>(You should get the right answer to within an order of magnitude, but note that we are treating a quantum mechanical system classically and so there will be large errors.)</em></p>
<img src="assets/img/figures/usaaao_nao/p4_usaaao_nao_2023_desc.svg" alt="USAAAO NAO 2023 P4 — Classical Magnetic Dipole–Dipole Model of the Hydrogen 21 cm Line" class="user-diagram" onclick="window.openImageModal(this)">`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Classical magnetic dipole–dipole interaction energy as an order-of-magnitude model for the neutral hydrogen (H I) \\(21\\text{ cm}\\) hyperfine spin-flip transition.</p>
<img src="assets/img/figures/usaaao_nao/p4_usaaao_nao_2023_sol.svg" alt="USAAAO NAO 2023 P4 Solution — Hyperfine Energy Splitting &amp; Anti-Aligned Ground State" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): General Dipole–Dipole Interaction Energy</strong></p>
<p>Placing dipole \\(\\vec{m}_1\\) in the magnetic field \\(\\vec{B}(\\vec{m}_2)\\) produced by dipole \\(\\vec{m}_2\\):</p>
<p>$$ U_{\\text{int}} = -\\vec{m}_1 \\cdot \\vec{B}(\\vec{m}_2) = -\\vec{m}_1 \\cdot \\left[\\frac{\\mu_0}{4\\pi}\\frac{3\\hat{r}(\\vec{m}_2 \\cdot \\hat{r}) - \\vec{m}_2}{r^3}\\right] = \\mathbf{-\\frac{\\mu_0}{4\\pi}\\frac{3(\\vec{m}_1 \\cdot \\hat{r})(\\vec{m}_2 \\cdot \\hat{r}) - \\vec{m}_1 \\cdot \\vec{m}_2}{r^3}} $$</p>
<p><em>(Notice this expression is completely symmetric in \\(\\vec{m}_1\\) and \\(\\vec{m}_2\\).)</em></p>
<p><strong>Part (b): Perpendicular Configuration at the Bohr Radius \\(a_0\\)</strong></p>
<p>When both magnetic moments are perpendicular to \\(\\vec{r}\\), \\(\\vec{m}_p \\cdot \\hat{r} = \\vec{m}_e \\cdot \\hat{r} = 0\\). Setting \\(r = a_0\\) gives:</p>
<p>$$ \\mathbf{U_{\\text{int}} = \\frac{\\mu_0}{4\\pi a_0^3}\\,\\vec{m}_p \\cdot \\vec{m}_e} $$</p>
<p><strong>Part (c): Lower-Energy Spin State</strong></p>
<p>Because the prefactor \\(\\frac{\\mu_0}{4\\pi a_0^3}\\) is positive, aligned magnetic moments give \\(\\vec{m}_p \\cdot \\vec{m}_e > 0\\) (higher energy) while anti-aligned moments give \\(\\vec{m}_p \\cdot \\vec{m}_e < 0\\) (lower energy). Thus, in this problem's sign convention (treating magnetic moments as parallel to spins, matching the official key — note that in true quantum mechanics the electron's negative charge reverses \\(\\vec{m}_e\\) relative to \\(\\vec{S}_e\\), while the Fermi contact term has an extra minus sign so the <em>parallel-spin</em> triplet state is indeed higher in energy and the <em>anti-parallel-spin</em> singlet state is lower!), the <strong>anti-aligned spin state</strong> is the lower energy state.</p>
<p><strong>Part (d): Predicted Wavelength of the Hyperfine Line</strong></p>
<p>The aligned state has \\(E_+ = +\\frac{\\mu_0}{4\\pi a_0^3}\\mu_e\\mu_p\\) and the anti-aligned state has \\(E_- = -\\frac{\\mu_0}{4\\pi a_0^3}\\mu_e\\mu_p\\), so the transition energy is:</p>
<p>$$ \\Delta E = E_+ - E_- = \\frac{2\\mu_0}{4\\pi a_0^3}\\mu_e\\mu_p = \\frac{\\mu_0}{4\\pi a_0^3}\\cdot\\frac{2.8(e\\hbar)^2}{2 m_e m_p} $$</p>
<p>Substituting \\(\\frac{\\mu_0}{4\\pi} = 10^{-7}\\text{ T}\\cdot\\text{m/A}\\), \\(a_0 = 5.292 \\times 10^{-11}\\text{ m}\\), \\(e = 1.602 \\times 10^{-19}\\text{ C}\\), \\(\\hbar = 1.0546 \\times 10^{-34}\\text{ J}\\cdot\\text{s}\\), \\(m_e = 9.109 \\times 10^{-31}\\text{ kg}\\), and \\(m_p = 1.673 \\times 10^{-27}\\text{ kg}\\):</p>
<p>$$ \\Delta E = 1.770 \\times 10^{-25}\\text{ J} = 1.105 \\times 10^{-6}\\text{ eV} \\approx 1.1 \\times 10^{-6}\\text{ eV} $$</p>
<p>Using \\(\\lambda = \\frac{hc}{\\Delta E}\\):</p>
<p>$$ \\lambda = \\frac{(6.626 \\times 10^{-34})(2.998 \\times 10^8)}{1.770 \\times 10^{-25}} = 1.122\\text{ m} \\approx \\mathbf{112\\text{ cm}} $$</p>
<p><em>Physical remark:</em> This classical estimate exceeds the exact \\(21.1\\text{ cm}\\) wavelength by a factor of \\(\\approx \\frac{16}{3} = 5.33\\) because the hydrogen \\(1s\\) electron wavefunction has nonzero probability density \\(|\\psi_{1s}(0)|^2 = \\frac{1}{\\pi a_0^3}\\) right at the proton, producing the stronger quantum-mechanical Fermi contact interaction \\(\\Delta E_{\\text{exact}} = \\frac{8}{3}\\frac{\\mu_0}{\\pi a_0^3}\\mu_e\\mu_p\\).</p>`
    },
    {
        uniqueId: "p5_usaaao_nao_2023",
        id: "P5",
        competition: "USAAAO",
        year: 2023,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T5",
        moduleName: "Stellar Structure and Atmospheres",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "7.2 / 10.0",
        title: "Quantum Tunneling and Proton–Proton Fusion in the Solar Core (Medium Q2)",
        description: `<p><span class="nao-points-tag">[Medium Q2 · 20 points]</span> Astrophysics studies both the smallest and largest scales of physics. The latter is one of the main focuses of cosmology. Here, we look into the former — the role of quantum mechanics in the astrophysics of stars. For this problem, assume that the Sun's core has a proton number density of \\(n_c \\approx 6 \\times 10^{31}\\text{ m}^{-3}\\) and temperature \\(T_c \\approx 15\\text{ million K}\\).</p>
<p class="nao-subpart"><strong>(a) (2 points)</strong> Suppose that two hydrogen nuclei (protons) are flying towards each other in equal and opposite directions, with an impact parameter (distance of closest approach) of \\(d \\approx 1\\text{ fm}\\). If all of this initial kinetic energy came from the average thermal energy of an ideal gas, what would be the requisite temperature \\(T_{\\text{classical}}\\) for "fusion" to occur?</p>
<p>In quantum mechanics, particles are described by wavefunctions \\(\\psi\\), whose squared norms \\(|\\psi|^2\\) govern the probability of finding the particle in a particular state (e.g., having a certain position, momentum, or energy). Particles are said to behave as waves with a wavelength given by the de Broglie wavelength \\(\\lambda = h/p\\), where \\(p\\) is the particle's momentum and \\(h\\) is Planck's constant. It's also convenient to define \\(p = \\hbar k\\), where \\(k\\) is the wavevector and \\(\\hbar = h/(2\\pi)\\).</p>
<p class="nao-subpart"><strong>(b) (2 points)</strong> Evaluate the de Broglie wavelength \\(\\lambda_{\\text{dB}}\\) in \\(\\text{fm}\\) (\\(1\\text{ fm} = 10^{-15}\\text{ m}\\)) for a proton with the average thermal energy of an ideal gas at the temperature of the Sun's core, \\(T_c\\).</p>
<p>In Figure 1, we see that it's classically impossible for a nucleus to make it through the potential barrier with \\(U_0 > E\\) (potential energy larger than the total energy). However, quantum mechanics gives a nonzero probability to "tunnel" through the barrier. To solve for \\(\\psi\\) in the regions before, inside, and after the barrier, we can use an ansatz \\(\\psi(x) = A e^{i k(x) x}\\), where \\(A\\) is a normalization constant and \\(k(x) = \\sqrt{\\frac{2m}{\\hbar^2}(E - V(x))}\\).</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2023/P5_fig1_USAAAO_NAO_2023.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="1D rectangular potential barrier of height U0 showing incident oscillating wavefunction, exponential decay inside classically forbidden region, and transmitted wavefunction"></div>
<p class="nao-subpart"><strong>(c) (2 points)</strong> In which regions of Figure 1 is \\(k\\) purely real? Purely imaginary?</p>
<p class="nao-subpart"><strong>(d) (2 points)</strong> Modeling the Sun's main fusion reaction as a single process where two protons and two neutrons combine to form a \\(\\text{He-4}\\) nucleus, calculate how much energy is released in a single fusion reaction.</p>
<p class="nao-subpart"><strong>(e) (6 points)</strong> Not every proton–proton collision results in fusion. Calculate the probability \\(P_{\\text{fusion}}\\) of fusion per proton necessary to sustain the Sun's current luminosity. You may assume \\(1\\%\\) of the Sun's mass is comprised of protons available for fusion. For this part, treat the fusion reaction as a collision between two protons (i.e., ignore the neutrons). Assume the cross section for collision is given by \\(\\pi\\lambda_{\\text{dB}}^2\\) where \\(\\lambda_{\\text{dB}}\\) is the de Broglie wavelength corresponding to being in thermal equilibrium at temperature \\(T_c\\).</p>
<p class="nao-subpart"><strong>(f) (6 points)</strong> Consider one proton (moving) in the potential of the other (at rest) in the simplified 1D model of Figure 1. Suppose that \\(U_0\\) is given by the Coulomb repulsion energy of the two protons at a distance \\(d \\approx 1\\text{ fm}\\) and that \\(b\\) is the approximate width of the barrier. Here, \\(b\\) is the distance of closest approach for a proton repelled by the Coulomb force with initial kinetic energy (outside the barrier) equal to the average thermal energy \\(E\\). Assuming the potential energy \\(V(x) = 0\\) outside the barrier, find the temperature \\(T_{\\text{quantum}}\\) such that the probability that protons can tunnel through the barrier and fuse is \\(P_{\\text{fusion}}\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Classical Coulomb barrier temperature vs. quantum-mechanical tunneling through a potential barrier in the Sun's core, collision rates, and solar luminosity budget.</p>
<img src="assets/img/figures/usaaao_nao/p5_usaaao_nao_2023_sol.svg" alt="USAAAO NAO 2023 P5 Solution — Proton–Proton Coulomb Barrier Tunneling Probability vs. Core Temperature" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Classical Fusion Temperature \\(T_{\\text{classical}}\\)</strong></p>
<p>Each proton carries average thermal kinetic energy \\(K = \\frac{3}{2}k_B T_{\\text{classical}}\\). When two protons approach head-on in the center-of-mass frame, their combined kinetic energy \\(2K = 3k_B T_{\\text{classical}}\\) converts into electrostatic potential energy at closest approach \\(d = 1\\text{ fm} = 10^{-15}\\text{ m}\\):</p>
<p>$$ 3k_B T_{\\text{classical}} = \\frac{e^2}{4\\pi\\varepsilon_0 d} = 2.307 \\times 10^{-13}\\text{ J} \\implies T_{\\text{classical}} = \\frac{2.307 \\times 10^{-13}}{3(1.381 \\times 10^{-23})} \\approx \\mathbf{5.57 \\times 10^9\\text{ K}} \\quad (\\approx \\mathbf{5.6 \\times 10^9\\text{ K}}) $$</p>
<p><strong>Part (b): Thermal de Broglie Wavelength \\(\\lambda_{\\text{dB}}\\) at \\(T_c = 1.5 \\times 10^7\\text{ K}\\)</strong></p>
<p>From \\(\\frac{3}{2}k_B T_c = \\frac{p^2}{2m_p} = \\frac{(h/\\lambda_{\\text{dB}})^2}{2m_p}\\):</p>
<p>$$ \\lambda_{\\text{dB}} = \\frac{h}{\\sqrt{3 m_p k_B T_c}} = \\frac{6.626 \\times 10^{-34}}{\\sqrt{3(1.673 \\times 10^{-27})(1.381 \\times 10^{-23})(1.5 \\times 10^7)}} \\approx 6.50 \\times 10^{-13}\\text{ m} = \\mathbf{650\\text{ fm}} $$</p>
<p><strong>Part (c): Regions Where \\(k(x)\\) is Real vs. Imaginary</strong></p>
<p>From \\(k(x) = \\sqrt{\\frac{2m}{\\hbar^2}(E - V(x))}\\):</p>
<ul>
<li><strong>Before and after the barrier</strong> (where \\(V(x) = 0 < E\\)): \\(E - V(x) > 0\\), so \\(k\\) is <strong>purely real</strong> (oscillating traveling waves).</li>
<li><strong>Inside the classically forbidden barrier</strong> (where \\(V(x) = U_0 > E\\)): \\(E - V(x) < 0\\), so \\(k\\) is <strong>purely imaginary</strong> (exponentially decaying evanescent wavefunction).</li>
</ul>
<p><strong>Part (d): Energy Released per \\(2p + 2n \\to {}^4\\text{He}\\) Fusion Reaction</strong></p>
<p>Using standard CODATA nuclear masses (\\(m_p = 1.007276\\text{ u}\\), \\(m_n = 1.008665\\text{ u}\\), \\(m_{^4\\text{He}} = 4.001506\\text{ u}\\)), the mass defect is \\(\\Delta m = 2m_p + 2m_n - m_{^4\\text{He}} = 0.030377\\text{ u} = 28.30\\text{ MeV}/c^2\\), giving:</p>
<p>$$ \\Delta E = \\Delta m\\,c^2 = \\mathbf{28.30\\text{ MeV}} = \\mathbf{4.53 \\times 10^{-12}\\text{ J}} $$</p>
<p><em>(Audit note: The official USAAAO solution printed \\(\\Delta m = 29.7\\text{ MeV}/c^2\\) and \\(\\Delta E \\approx 4.75 \\times 10^{-12}\\text{ J}\\); both values differ by only \\(5\\%\\) and yield the same order-of-magnitude probability \\(P_{\\text{fusion}} \\sim 10^{-31}\\) below.)</em></p>
<p><strong>Part (e): Required Fusion Probability per Collision \\(P_{\\text{fusion}}\\)</strong></p>
<p>With \\(v_{\\text{rms}} = \\sqrt{\\frac{3k_B T_c}{m_p}} = 6.10 \\times 10^5\\text{ m/s}\\), the collision rate experienced by a single proton is:</p>
<p>$$ R_c = n_c (\\pi\\lambda_{\\text{dB}}^2) v_{\\text{rms}} = (6 \\times 10^{31})\\,\\pi(6.50 \\times 10^{-13})^2 (6.10 \\times 10^5) \\approx 4.85 \\times 10^{13}\\text{ s}^{-1} \\quad (\\approx 5 \\times 10^{13}\\text{ s}^{-1}) $$</p>
<p>To sustain the solar luminosity \\(L_\\odot = 3.828 \\times 10^{26}\\text{ W}\\), the total number of fusion reactions per second is \\(N = \\frac{L_\\odot}{\\Delta E} \\approx 8.1\\text{–}8.4 \\times 10^{37}\\text{ s}^{-1}\\). Given \\(N_p = \\frac{0.01 M_\\odot}{m_p} = 1.19 \\times 10^{55}\\) available core protons, the required fusion rate per proton is \\(R_f = \\frac{N}{N_p} \\approx 6.8 \\times 10^{-18}\\text{ s}^{-1}\\). Dividing by the collision rate \\(R_c\\):</p>
<p>$$ P_{\\text{fusion}} = \\frac{R_f}{R_c} \\approx \\frac{6.8 \\times 10^{-18}\\text{ s}^{-1}}{4.85 \\times 10^{13}\\text{ s}^{-1}} \\approx 1.4 \\times 10^{-31} \\approx \\mathbf{10^{-31}} $$</p>
<p><strong>Part (f): Quantum Tunneling Temperature \\(T_{\\text{quantum}}\\)</strong></p>
<p>Inside the barrier of height \\(U_0 = \\frac{e^2}{4\\pi\\varepsilon_0 d} = 2.307 \\times 10^{-13}\\text{ J}\\) and width \\(b = \\frac{e^2}{4\\pi\\varepsilon_0 E}\\), the imaginary wavevector magnitude is \\(\\alpha = \\sqrt{\\frac{2m_p}{\\hbar^2}(U_0 - E)} \\approx \\sqrt{\\frac{2m_p U_0}{\\hbar^2}}\\) (since \\(U_0 \\gg E\\)). The wavefunction amplitude decays as \\(e^{-\\alpha b}\\), so the tunneling probability goes as \\(|\\psi_{\\text{exit}}/\\psi_{\\text{inc}}|^2 \\approx e^{-2\\alpha b}\\):</p>
<p>$$ P_{\\text{fusion}} = \\exp\\!\\left(-2\\sqrt{\\frac{2m_p U_0}{\\hbar^2}} \\cdot \\frac{e^2}{4\\pi\\varepsilon_0 E}\\right) $$</p>
<p>Taking the natural logarithm and solving for \\(E = \\frac{3}{2}k_B T_{\\text{quantum}}\\):</p>
<p>$$ E = \\frac{2\\sqrt{2m_p U_0}}{\\hbar \\ln(1/P_{\\text{fusion}})} \\cdot \\frac{e^2}{4\\pi\\varepsilon_0} = \\frac{2\\sqrt{2(1.673 \\times 10^{-27})(2.307 \\times 10^{-13})}}{(1.0546 \\times 10^{-34})\\ln(10^{31})} (2.307 \\times 10^{-28}) \\approx 1.70 \\times 10^{-15}\\text{ J} $$</p>
<p>$$ T_{\\text{quantum}} = \\frac{2E}{3k_B} \\approx 8.2 \\times 10^7\\text{ K} \\approx \\mathbf{80\\text{ million K}} $$</p>
<p>Notice \\(T_{\\text{quantum}} / T_{\\text{classical}} \\sim 0.01\\), confirming our \\(U_0 \\gg E\\) assumption and showing how quantum tunneling slashes the required solar core temperature by nearly two orders of magnitude (a full 3D WKB Gamow-peak treatment with Maxwell–Boltzmann high-energy tails lowers this further to the actual \\(15\\text{ million K}\\)).</p>`
    },
    {
        uniqueId: "p6_usaaao_nao_2023",
        id: "P6",
        competition: "USAAAO",
        year: 2023,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T9",
        moduleName: "Planetary Systems and Formation",
        difficultyClass: "medium",
        icon: "fire",
        difficultyText: "6.5 / 10.0",
        title: "Into the Wilds: Miniature Solar System & Modified Gravity (Medium Q3)",
        description: `<p><span class="nao-points-tag">[Medium Q3 · 25 points]</span> <em>Into the Wilds</em></p>
<p>You are an astronaut exploring uncharted parts of space in your trusty spaceship, when suddenly you fall into a magical portal to another universe! Looking for a way back home, you fly to the nearest solar system. Just like normal solar systems, it is home to several planets in orbit around a star — except with one minor difference: it's miniature! The star is only \\(4\\text{ kilometers}\\) in diameter, and the whole solar system could fit within a small country back home on Earth.</p>
<p>You know your astrophysics well enough to know that this should be impossible! The only explanation is that some law of physics works differently in this universe. Since you're still alive, chemistry must be unchanged, so quantum mechanics and electromagnetism must work the same as you're used to. Therefore, the only thing that can be different is gravity. You decide to do some experiments around the solar system to figure out exactly what is different about gravity here.</p>
<p class="nao-subpart"><strong>(a) (10 points)</strong> First you measure the orbital periods \\(t_i\\) and orbital semi-major axes \\(a_i\\) of the planets in the solar system. You name the planets P1 through P5, because you are incredibly unoriginal. Your data is as follows:</p>
<div class="nao-table-wrap"><table class="nao-table">
<thead><tr><th>Planet</th><th>\\(a\\) (km)</th><th>\\(t\\) (minutes:seconds)</th></tr></thead>
<tbody>
<tr><td>P1</td><td>5.1</td><td>1:51</td></tr>
<tr><td>P2</td><td>9.0</td><td>4:10</td></tr>
<tr><td>P3</td><td>12.1</td><td>6:38</td></tr>
<tr><td>P4</td><td>17.0</td><td>11:02</td></tr>
<tr><td>P5</td><td>20.3</td><td>14:46</td></tr>
</tbody>
</table></div>
<p>Based on this data, do you think that gravity here follows an inverse square law? Justify your answer with calculations and/or drawing an appropriate plot. (You needn't be too formal with statistics here; any well-reasoned argument will get full credit.)</p>
<p class="nao-subpart"><strong>(b) (3 points)</strong> If the mass of the star is \\(M\\) and the gravitational constant in this universe is \\(G'\\), then what is \\(G'M\\)?</p>
<p class="nao-subpart"><strong>(c) (5 points)</strong> After narrowly escaping being eaten by P5's local fauna, you penetrate the stormy atmosphere of P4 to find that it's made almost entirely of water (\\(\\rho = 997\\text{ kg/m}^3\\)) with a radius of \\(500\\text{ m}\\). While standing in your ship floating on the water's surface, you experience a heavy gravitational pull — \\(2\\) times what you're used to on Earth. What is the gravitational constant \\(G'\\) in this universe?</p>
<p class="nao-subpart"><strong>(d) (2 points)</strong> What is the mass of this solar system's star?</p>
<p class="nao-subpart"><strong>(e) (5 points)</strong> You notice that this star looks yellowish-orange, suggesting its surface temperature is a little lower than that of the Sun. Taking a spectrum, you measure that this star's spectral radiance peaks at a wavelength of \\(916\\text{ nm}\\). The lifetime of a star can be roughly estimated based on its luminosity and the mass of fuel it has available to burn*. Use a simple scaling argument to roughly estimate the lifetime of this solar system's sun. Explain your reasoning. <em>(Hint: use our Sun's lifetime of \\(10^{10}\\text{ years}\\) as a reference point.)</em></p>
<p style="font-size: 0.9em; color: var(--text-muted);">*A more careful calculation shows that the temperature at the core of the star wouldn't actually be enough to ignite fusion, so nuclear physics must work differently here in order for fusion to be possible. Let's ignore that for the sake of this question, though.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Testing the inverse-square law via Kepler's Third Law (\\(t^2 / a^3 = \\text{const}\\)), determining \\(G'\\) from planetary surface gravity, and stellar fuel-to-luminosity lifetime scaling via Wien's and Stefan–Boltzmann laws.</p>
<img src="assets/img/figures/usaaao_nao/p6_usaaao_nao_2023_sol.svg" alt="USAAAO NAO 2023 P6 Solution — Kepler&#x27;s Third Law Verification &amp; Modified Gravity G&#x27;" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Testing the Inverse-Square Law (Kepler's Third Law)</strong></p>
<p>If gravity follows an inverse-square force law (\\(F \\propto r^{-2}\\)), then Kepler's Third Law requires the ratio \\(t^2 / a^3\\) to be constant for all planets orbiting the same star (equivalently, \\(\\log t\\) vs. \\(\\log a\\) is a straight line with slope \\(\\frac{3}{2}\\)). Converting each period to decimal minutes and computing \\(t^2 / a^3\\):</p>
<div class="nao-table-wrap"><table class="nao-table">
<thead><tr><th>Planet</th><th>\\(a\\) (km)</th><th>\\(t\\) (min)</th><th>\\(t^2/a^3\\) (\\(10^{-2}\\text{ min}^2\\text{ km}^{-3}\\))</th></tr></thead>
<tbody>
<tr><td>P1</td><td>5.1</td><td>1.850</td><td>2.58</td></tr>
<tr><td>P2</td><td>9.0</td><td>4.167</td><td>2.38</td></tr>
<tr><td>P3</td><td>12.1</td><td>6.633</td><td>2.48</td></tr>
<tr><td>P4</td><td>17.0</td><td>11.033</td><td>2.48</td></tr>
<tr><td>P5</td><td>20.3</td><td>14.767</td><td>2.61 <em>(2.57 if \\(a=20.4\\))</em></td></tr>
</tbody>
</table></div>
<p>The mean ratio is \\(\\overline{t^2/a^3} = 2.51 \\times 10^{-2}\\text{ min}^2\\text{ km}^{-3}\\) (official key: \\(2.50 \\times 10^{-2}\\text{ min}^2\\text{ km}^{-3}\\)) with a tiny standard deviation of \\(0.08 \\times 10^{-2}\\text{ min}^2\\text{ km}^{-3}\\) (\\(\\approx 3\\%\\) scatter, consistent with measurement noise, and zero monotonic trend with \\(a\\)). Equivalently, a log–log linear regression yields slope \\(1.50 \\pm 0.02\\), matching \\(3/2\\). Therefore, <strong>yes — gravity follows an inverse-square law</strong> in this universe.</p>
<p><strong>Part (b): Gravitational Parameter \\(G'M\\)</strong></p>
<p>Converting \\(\\overline{t^2/a^3} = 2.50 \\times 10^{-2}\\text{ min}^2\\text{ km}^{-3}\\) to SI units (\\(\\times \\frac{60^2}{1000^3} = 3.6 \\times 10^{-6}\\text{ s}^2\\text{ m}^{-3}\\)) gives \\(t^2/a^3 = 9.00 \\times 10^{-8}\\text{ s}^2\\text{ m}^{-3}\\). From Kepler's Third Law \\(\\frac{t^2}{a^3} = \\frac{4\\pi^2}{G'M}\\):</p>
<p>$$ G'M = \\frac{4\\pi^2}{t^2/a^3} = \\frac{4\\pi^2}{9.00 \\times 10^{-8}\\text{ s}^2\\text{ m}^{-3}} \\approx \\mathbf{4.39 \\times 10^8\\text{ m}^3\\text{ s}^{-2}} $$</p>
<p><em>(Using the exact unrounded mean \\(2.506 \\times 10^{-2}\\) gives \\(4.38 \\times 10^8\\text{ m}^3\\text{ s}^{-2}\\).)</em></p>
<p><strong>Part (c): Gravitational Constant \\(G'\\) from Planet P4</strong></p>
<p>The mass of the spherical water planet P4 (\\(r = 500\\text{ m}\\), \\(\\rho = 997\\text{ kg/m}^3\\)) is:</p>
<p>$$ m = \\frac{4}{3}\\pi r^3 \\rho = \\frac{4}{3}\\pi (500\\text{ m})^3 (997\\text{ kg/m}^3) = 5.22 \\times 10^{11}\\text{ kg} $$</p>
<p>With surface gravity \\(g_{\\text{P4}} = 2g_\\oplus = 2(9.81\\text{ m/s}^2) = 19.62\\text{ m/s}^2 = \\frac{G'm}{r^2}\\):</p>
<p>$$ G' = \\frac{g_{\\text{P4}} r^2}{m} = \\frac{(19.62)(500)^2}{5.22 \\times 10^{11}} \\approx \\mathbf{9.4 \\times 10^{-6}\\text{ m}^3\\text{ kg}^{-1}\\text{ s}^{-2}} $$</p>
<p><em>(Roughly \\(1.4 \\times 10^5\\) times stronger than our universe's \\(G = 6.674 \\times 10^{-11}\\)!)</em></p>
<p><strong>Part (d): Mass of the Star \\(M\\)</strong></p>
<p>$$ M = \\frac{G'M}{G'} = \\frac{4.39 \\times 10^8\\text{ m}^3\\text{ s}^{-2}}{9.40 \\times 10^{-6}\\text{ m}^3\\text{ kg}^{-1}\\text{ s}^{-2}} \\approx \\mathbf{4.7 \\times 10^{13}\\text{ kg}} $$</p>
<p><strong>Part (e): Stellar Lifetime Scaling Estimate</strong></p>
<p>Empirical main-sequence scalings like \\(\\tau \\propto M^{-2.5}\\) cannot be used because \\(G'\\) is different! Instead, by basic energy conservation, a star's lifetime is proportional to its available nuclear fuel (\\(\\propto M\\)) divided by its energy expenditure rate (luminosity \\(L\\)):</p>
<p>$$ \\tau_{\\star} \\approx \\tau_\\odot \\left(\\frac{M_{\\star}}{M_\\odot}\\right)\\left(\\frac{L_\\odot}{L_{\\star}}\\right) $$</p>
<p>From Wien's Displacement Law, the surface temperature is \\(T_{\\star} = \\frac{2.898 \\times 10^{-3}\\text{ m}\\cdot\\text{K}}{916 \\times 10^{-9}\\text{ m}} = 3164\\text{ K}\\). With stellar radius \\(R_{\\star} = \\frac{4\\text{ km}}{2} = 2000\\text{ m}\\), the Stefan–Boltzmann luminosity is:</p>
<p>$$ L_{\\star} = 4\\pi R_{\\star}^2 \\sigma T_{\\star}^4 = 4\\pi (2000)^2 (5.670 \\times 10^{-8})(3164)^4 \\approx 2.86 \\times 10^{14}\\text{ W} \\quad (\\text{official key: } 3.23 \\times 10^{14}\\text{ W}) $$</p>
<p>Substituting \\(\\tau_\\odot = 10^{10}\\text{ yr}\\), \\(M_\\odot = 1.988 \\times 10^{30}\\text{ kg}\\), and \\(L_\\odot = 3.828 \\times 10^{26}\\text{ W}\\):</p>
<p>$$ \\tau_{\\star} = (10^{10}\\text{ yr})\\left(\\frac{4.67 \\times 10^{13}}{1.988 \\times 10^{30}}\\right)\\left(\\frac{3.828 \\times 10^{26}}{2.86 \\times 10^{14}}\\right) \\approx \\mathbf{3.1 \\times 10^5\\text{ years}} \\approx \\mathbf{3 \\times 10^5\\text{ years}} $$</p>
<p><em>(Inspired by the planetary system of the 2019 video game <strong>Outer Wilds</strong>!)</em></p>`
    },
    {
        uniqueId: "p7_usaaao_nao_2023",
        id: "P7",
        competition: "USAAAO",
        year: 2023,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "8.8 / 10.0",
        title: "The Sundial II: Reconstructing a Tilted Gnomon Stick (Long Q1)",
        description: `<p><span class="nao-points-tag">[Long Q1 · 45 points]</span> <em>The Sundial II</em></p>
<p>After gaining an understanding of a sundial, and how the path of the shadow is a straight line on the equinoxes running from due West to due East, Leo now wants to create his own. At \\(6\\text{ am}\\) on March 20th, as the Sun is rising, Leo, who is at \\((40^\\circ\\text{N}, 75^\\circ\\text{W})\\), plants a (straight) stick vertically on the ground. At that moment, he marks out a (finite) line on the ground in the direction of the shadow of the stick at that moment, labeling it with the current time. Every hour afterwards, on the hour, he marks out a new line in the current direction of the shadow.</p>
<p>For the following two parts (<strong>10 points total</strong>), either show a calculation or explain your answer for credit. Calculating specific values is not necessary, but may help with later parts.</p>
<p class="nao-subpart"><strong>(a)</strong> Is the angle between the lines corresponding to \\(12\\text{ pm}\\) and \\(1\\text{ pm}\\) greater than, equal to, or less than \\(15^\\circ\\)?</p>
<p class="nao-subpart"><strong>(b)</strong> Is the angle between the lines corresponding to \\(5\\text{ pm}\\) and \\(6\\text{ pm}\\) greater than, equal to, or less than \\(15^\\circ\\)?</p>
<p>At \\(6\\text{ pm}\\), after drawing his last line, the Sun sets. Leo starts cleaning up his setup, taking down the stick. To check his calculations against experiment, Leo measures the angles between pairs of lines on the ground. Using a very precise protractor, he gets the following values (rolling sums are also provided):</p>
<div class="nao-table-wrap"><table class="nao-table">
<thead><tr><th>Lines</th><th>Angle (degrees)</th><th>From 6am (degrees)</th></tr></thead>
<tbody>
<tr><td>6am–7am</td><td>9.00570</td><td>9.00570</td></tr>
<tr><td>7am–8am</td><td>9.48468</td><td>18.49038</td></tr>
<tr><td>8am–9am</td><td>10.90026</td><td>29.39064</td></tr>
<tr><td>9am–10am</td><td>13.56767</td><td>42.95832</td></tr>
<tr><td>10am–11am</td><td>17.77405</td><td>60.73237</td></tr>
<tr><td>11am–12pm</td><td>22.66646</td><td>83.39883</td></tr>
<tr><td>12pm–1pm</td><td>24.81144</td><td>108.21027</td></tr>
<tr><td>1pm–2pm</td><td>21.90336</td><td>130.11363</td></tr>
<tr><td>2pm–3pm</td><td>16.95555</td><td>147.06918</td></tr>
<tr><td>3pm–4pm</td><td>13.00713</td><td>160.07630</td></tr>
<tr><td>4pm–5pm</td><td>10.58101</td><td>170.65731</td></tr>
<tr><td>5pm–6pm</td><td>9.34269</td><td>180.00000</td></tr>
</tbody>
</table></div>
<p>Notably, he finds that they deviate from the values he expects! After frantically checking his calculations and measurements and finding no discrepancies, Leo suspects that the stick might have been slightly tilted. Unfortunately, he took down the stick already, and so can no longer measure it directly. To help Leo out, we'd like to reconstruct the parameters of the stick tilt. Ignore atmospheric refraction and the equation of time. (<strong>35 points total for parts c–g</strong>)</p>
<p class="nao-subpart"><strong>(c)</strong> To start, define a 2-D coordinate system for the ground, where the \\(x\\)-axis points due North and the \\(y\\)-axis points due East. Choose and clearly indicate an appropriate origin.</p>
<p class="nao-subpart"><strong>(d)</strong> Choose a specific time during the day when the Sun is above the horizon. In your coordinate system, compute the coordinates of the tip of the shadow. Clearly indicate the chosen time and any assumptions made, and justify assumptions if they are not general.</p>
<p class="nao-subpart"><strong>(e)</strong> From these coordinates and other information, find a condition on the location of the other end of the stick. Provide your answer as a linear equation in the form \\(y = mx + b\\) for some \\(m, b\\).</p>
<p class="nao-subpart"><strong>(f)</strong> Determine more conditions as necessary, and solve to find the coordinates of the other end of the stick.</p>
<p class="nao-subpart"><strong>(g)</strong> Determine the angle, from the vertical, that the stick was tilted, and in what direction. <em>(Due to small values involved, carry calculations to at least 4 decimal places. Answers to the final part will be integers.)</em></p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Spherical trigonometry of equinox azimuth rate \\(dA/dt\\) vs. hour angle, projective invariance of shadow tips for a tilted stick, and solving intersecting shadow lines to recover 3D gnomon tilt.</p>
<p><strong>Parts (a) &amp; (b): Comparing Hourly Azimuth Changes to \\(15^\\circ\\)</strong></p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2023/P7_fig1_USAAAO_NAO_2023.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Celestial sphere diagram showing equinox solar positions C12, C1, C5, C6 and projected horizon azimuth arcs theta1 and theta2"></div>
<p>For a vertical stick, the shadow points directly opposite the Sun's azimuth, so the angle between hourly shadow lines equals the Sun's change in azimuth. On March 20 (spring equinox, \\(\\delta = 0^\\circ\\)), the Sun travels uniformly along the celestial equator at \\(15^\\circ/\\text{hr}\\), and \\(75^\\circ\\text{W}\\) is the exact central meridian of UTC\\(-5\\), so solar time equals local clock time (noon = meridian transit, \\(6\\text{ pm}\\) = due West sunset).</p>
<ul>
<li><strong>(a) 12pm to 1pm:</strong> Consider right spherical triangle \\(\\triangle Z C_{12} C_1\\) with \\(\\angle Z C_{12} C_1 = 90^\\circ\\), arc \\(C_{12} C_1 = 15^\\circ\\), and angle \\(\\angle C_{12} Z C_1 = \\theta_1\\). By the spherical law of sines:
$$ \\frac{\\sin\\theta_1}{\\sin 15^\\circ} = \\frac{\\sin 90^\\circ}{\\sin Z C_1} = \\frac{1}{\\sin Z C_1} > 1 \\quad (\\text{since } Z C_1 < 90^\\circ) $$
Therefore \\(\\mathbf{\\theta_1 > 15^\\circ}\\) (specifically \\(\\approx 22.63^\\circ\\) at \\(\\phi = 40^\\circ\\text{N}\\)).</li>
<li><strong>(b) 5pm to 6pm:</strong> Consider right spherical triangle \\(\\triangle C_5 H_5 W\\) with \\(\\angle C_5 H_5 W = 90^\\circ\\), hypotenuse \\(C_5 W = 15^\\circ\\), and horizon leg \\(H_5 W = \\theta_2\\). By the spherical Pythagorean theorem (law of cosines):
$$ \\cos(C_5 H_5) \\cos\\theta_2 = \\cos 15^\\circ \\implies \\cos\\theta_2 = \\frac{\\cos 15^\\circ}{\\cos(C_5 H_5)} > \\cos 15^\\circ \\implies \\mathbf{\\theta_2 < 15^\\circ} $$
(Specifically \\(\\approx 9.63^\\circ\\) at \\(\\phi = 40^\\circ\\text{N}\\).)</li>
</ul>
<p><strong>Part (c): Optimal 2-D Coordinate System ("Tip-Projection Origin")</strong></p>
<p>Drop a perpendicular from the <strong>tip of the tilted stick</strong> straight down to the ground, and set that foot point to be the <strong>origin \\((0, 0)\\)</strong>, with \\(+x\\) pointing due North and \\(+y\\) pointing due East. Let \\(h_0\\) be the vertical height of the stick's tip above the ground. Because the entire problem is scale-invariant (only angles are measured), \\(h_0\\) cancels out at the end. Crucially, the ground position of the <em>shadow tip</em> depends <strong>only</strong> on the position of the stick's tip and the Sun — completely independent of where the stick's base sits!</p>
<p><strong>Part (d): Shadow Tip Coordinates at \\(T = +1\\text{ hr}\\) (1:00 PM)</strong></p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2023/P7_fig2_USAAAO_NAO_2023.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Celestial sphere diagram showing triangles ZEC and ECH used to compute equinox solar altitude h and azimuth a at time T"></div>
<p>For time \\(T\\) hours after solar noon (\\(T \\in (-6, 6)\\)), the Sun's arc along the celestial equator from due East is \\(EC = 15^\\circ(T + 6)\\). At \\(\\phi = 40^\\circ\\), the spherical law of cosines in \\(\\triangle ZEC\\) (with \\(ZE = 90^\\circ\\), \\(\\angle ZEC = \\phi\\)) gives:</p>
<p>$$ \\sin h = \\cos ZC = \\sin(EC)\\cos\\phi $$
$$ \\cos(EH) = \\frac{\\cos(EC)}{\\cos h}, \\qquad a = 90^\\circ + EH $$</p>
<p>Choosing <strong>1:00 PM (\\(T = +1\\text{ hr}\\), \\(EC = 105^\\circ\\))</strong>:</p>
<p>$$ \\sin h = \\sin 105^\\circ \\cos 40^\\circ = 0.73994 \\implies h = 47.72648^\\circ $$
$$ \\cos(EH) = \\frac{\\cos 105^\\circ}{\\cos 47.72648^\\circ} = -0.38476 \\implies EH = 112.62906^\\circ \\implies a = 202.62906^\\circ $$</p>
<p>With \\(+x\\) North and \\(+y\\) East, azimuth \\(a\\) is measured clockwise from \\(+x\\) toward \\(+y\\). Opposite the Sun, the shadow tip lies at \\((x_1, y_1) = -\\frac{h_0}{\\tan h}(\\cos a, \\sin a)\\):</p>
<p>$$ (x_1, y_1) = \\mathbf{(0.83910,\\, 0.34978)\\,h_0} $$</p>
<p><em>(Notice \\(x_1 = h_0 \\tan 40^\\circ = 0.83910\\,h_0\\) — the constant equinox shadow line derived in 2022 NAO Sundial I!)</em></p>
<p><strong>Part (e): Linear Equation for the Stick's Base \\((x_b, y_b)\\)</strong></p>
<p>Every observed shadow line connects the stick's <em>base</em> \\((x_b, y_b)\\) to the shadow tip \\((x_1, y_1)\\) along the measured shadow azimuth! At 6:00 AM (sunrise due East), the Sun's rays travel horizontally due West, so the 6:00 AM shadow points due West (azimuth \\(270^\\circ\\)). Thus for any table entry with rolling angle \\(\\theta\\) from the 6:00 AM line, the shadow ray points at azimuth \\(270^\\circ + \\theta\\), which makes angle \\(\\theta - 90^\\circ\\) with the \\(+x\\)-axis (North), giving slope \\(m = \\tan(\\theta - 90^\\circ)\\).</p>
<p>For 1:00 PM, the table gives \\(\\theta_{1\\text{pm}} = 108.21027^\\circ\\):</p>
<p>$$ m_1 = \\tan(108.21027^\\circ - 90^\\circ) = \\tan(18.21027^\\circ) = 0.32898 $$
$$ b_1 = y_1 - m_1 x_1 = (0.34978 - 0.32898 \\times 0.83910)\\,h_0 = 0.07373\\,h_0 $$</p>
<p>Hence the base of the stick must lie on the line:</p>
<p>$$ \\mathbf{y = 0.32898\\,x + 0.07373\\,h_0} $$</p>
<p><strong>Part (f): Second Condition (Noon, \\(T = 0\\)) &amp; Base Coordinates</strong></p>
<p>Choosing solar noon (\\(T = 0\\), 12:00 PM), the Sun is due South (\\(a = 180^\\circ\\)) at altitude \\(h = 90^\\circ - \\phi = 50^\\circ\\), so the shadow tip is directly North of the origin at:</p>
<p>$$ (x_0, y_0) = \\left(\\frac{h_0}{\\tan 50^\\circ},\\, 0\\right) = (0.83910,\\, 0)\\,h_0 $$</p>
<p>From the table, \\(\\theta_{12\\text{pm}} = 83.39883^\\circ\\), giving slope and intercept:</p>
<p>$$ m_0 = \\tan(83.39883^\\circ - 90^\\circ) = \\tan(-6.60117^\\circ) = -0.11572 $$
$$ b_0 = 0 - (-0.11572)(0.83910\\,h_0) = 0.09710\\,h_0 $$
$$ y = -0.11572\\,x + 0.09710\\,h_0 $$</p>
<p>Intersecting the two lines for the stick's base \\((x_b, y_b)\\):</p>
<p>$$ 0.32898\\,x_b + 0.07373\\,h_0 = -0.11572\\,x_b + 0.09710\\,h_0 \\implies 0.44470\\,x_b = 0.02337\\,h_0 \\implies x_b = 0.05255\\,h_0 $$
$$ y_b = -0.11572(0.05255\\,h_0) + 0.09710\\,h_0 = 0.09102\\,h_0 $$</p>
<p>Thus the base of the stick lies at \\(\\mathbf{(x_b, y_b) = (0.05255,\\, 0.09102)\\,h_0}\\).</p>
<p><strong>Part (g): Angle and Direction of Stick Tilt</strong></p>
<p>Since the stick's tip is directly above the origin \\((0, 0)\\) and its base is at \\((0.05255, 0.09102)h_0\\), the horizontal displacement vector <em>from base to tip</em> (the direction in which the stick leans) is:</p>
<p>$$ \\vec{\\Delta} = (0, 0) - (x_b, y_b) = (-0.05255,\\, -0.09102)\\,h_0 $$</p>
<p>Its horizontal length is \\(|\\vec{\\Delta}| = \\sqrt{(-0.05255)^2 + (-0.09102)^2}\\,h_0 = 0.10510\\,h_0\\), so the tilt angle from the vertical is:</p>
<p>$$ \\theta_{\\text{tilt}} = \\arctan\\!\\left(\\frac{0.10510\\,h_0}{h_0}\\right) = \\mathbf{6^\\circ} $$</p>
<p>Both components are negative (South and West), with azimuth measured clockwise from North (\\(+x\\)) toward East (\\(+y\\)):</p>
<p>$$ \\text{Azimuth} = 180^\\circ + \\arctan\\!\\left(\\frac{0.09102}{0.05255}\\right) = 180^\\circ + 60.00^\\circ = \\mathbf{240^\\circ} \\quad (\\text{i.e., } \\mathbf{60^\\circ\\text{ West of South / WSW}}) $$</p>`
    },
    {
        uniqueId: "p8_usaaao_nao_2023",
        id: "P8",
        competition: "USAAAO",
        year: 2023,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "8.8 / 10.0",
        title: "Interstellar Comet 'Scratcher Crab': Hyperbolic Orbital Elements & Proper Motion (Long Q2)",
        description: `<p><span class="nao-points-tag">[Long Q2 · 40 points]</span> A new interstellar comet is about to enter the Solar System, and Erez is really excited to calculate some Keplerian elements on its approach and figure out where it's going! The comet, dubbed <em>Scratcher Crab</em> by the astronomical community (for no particular reason), is approaching the Solar System with a velocity of \\(29.8\\text{ km/s}\\) from the direction of Altair, which has equatorial coordinates \\(\\alpha = 19^{\\text{h}} 51^{\\text{m}}\\), \\(\\delta = 8^\\circ 51'\\). If the comet were to continue traveling in a straight line with its current velocity, its closest approach to the Sun would be at a distance of \\(1\\text{ AU}\\), and on March 21st, the comet would briefly be in superior conjunction.</p>
<p>For reference, here is a diagram of orbital elements. Note that the longitude of the ascending node is measured from Aries (\\(\\Upsilon\\)) and the argument of the periapsis is measured from the ascending node:</p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2023/P8_fig1_USAAAO_NAO_2023.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Standard 3D Keplerian orbital elements diagram showing reference direction Aries, inclination i, longitude of ascending node Omega, argument of periapsis omega, and true anomaly nu"></div>
<p class="nao-subpart"><strong>(a) (6 points)</strong> What are the eccentricity and semi-major axis of the orbit?</p>
<p class="nao-subpart"><strong>(b) (6 points)</strong> What are the inclination of the orbit and the longitude of the ascending node, both measured with reference to the equatorial plane (not the ecliptic)?</p>
<p class="nao-subpart"><strong>(c) (6 points)</strong> What is the angular distance between the incoming and outgoing trajectories of the comet?</p>
<p class="nao-subpart"><strong>(d) (6 points)</strong> What is the argument of the periapsis?</p>
<p class="nao-subpart"><strong>(e) (6 points)</strong> What are the exit coordinates of the comet (in equatorial coordinates)?</p>
<p class="nao-subpart"><strong>(f) (10 points)</strong> Erez wants to check his calculations by making some observations when the comet crosses the plane of the ecliptic. At this time, what is the proper motion of the comet in the Sun's frame of reference (not the Earth's)? Give your answer in its equatorial components \\(\\mu_\\alpha, \\mu_\\delta\\).</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Hyperbolic Keplerian orbits (\\(a < 0\\), \\(e > 1\\), impact parameter \\(b\\)), 3D orbital orientation via spherical trigonometry, deflection angle, exit radiant, and heliocentric proper motion at the node.</p>
<img src="assets/img/figures/usaaao_nao/p8_usaaao_nao_2023_sol.svg" alt="USAAAO NAO 2023 P8 Solution — Rectangular Hyperbola (e = √2) &amp; Nodal Geometry of &#x27;Scratcher Crab&#x27;" class="user-diagram" onclick="window.openImageModal(this)">
<p><strong>Part (a): Semi-Major Axis \\(a\\) and Eccentricity \\(e\\)</strong></p>
<p>Far from the Sun (\\(r \\to \\infty\\)), the specific orbital energy is \\(\\varepsilon = \\frac{1}{2}v_\\infty^2 = -\\frac{\\mu}{2a}\\) (with standard hyperbolic convention \\(a < 0\\), \\(\\mu = GM_\\odot = 1.3271 \\times 10^{20}\\text{ m}^3\\text{ s}^{-2}\\), \\(v_\\infty = 29{,}800\\text{ m/s}\\)):</p>
<p>$$ a = -\\frac{\\mu}{v_\\infty^2} = -\\frac{1.3271 \\times 10^{20}}{(29{,}800)^2} = \\mathbf{-1.495 \\times 10^{11}\\text{ m}} \\approx \\mathbf{-1.00\\text{ AU}} \\quad (|a| = 1.495 \\times 10^{11}\\text{ m}) $$</p>
<p>For a hyperbola, the asymptotic impact parameter equals the semi-minor axis \\(b = 1\\text{ AU} = 1.496 \\times 10^{11}\\text{ m}\\), and the semi-latus rectum is \\(p = \\frac{l^2}{\\mu} = \\frac{(b v_\\infty)^2}{\\mu} = -\\frac{b^2}{a} = 1.4975 \\times 10^{11}\\text{ m}\\). Thus:</p>
<p>$$ e = \\sqrt{1 - \\frac{p}{a}} = \\sqrt{1 + \\frac{b^2}{a^2}} = \\sqrt{1 + (1.001)^2} = \\mathbf{1.415} \\approx \\mathbf{\\sqrt{2}} $$</p>
<p><strong>Part (b): Equatorial Longitude of Ascending Node \\(\\Omega\\) and Inclination \\(i\\)</strong></p>
<p>The orbital plane is uniquely determined by the Sun and the comet's unperturbed straight-line approach. On March 21st (vernal equinox), the Sun lies at the First Point of Aries \\(\\Upsilon = (0^\\circ, 0^\\circ)\\); being in <em>superior conjunction</em> on that date means the comet passes directly behind the Sun at equatorial coordinates \\((0^\\circ, 0^\\circ)\\). Therefore the orbital plane passes through the Sun, Altair (\\(\\alpha = 19^{\\text{h}} 51^{\\text{m}} = 297.75^\\circ\\), \\(\\delta = +8^\\circ 51' = +8.85^\\circ\\)), and \\(\\Upsilon = (0^\\circ, 0^\\circ)\\).</p>
<p>Because the comet enters from the northern hemisphere (\\(\\delta = +8^\\circ 51' > 0\\)) heading toward \\(\\Upsilon\\), it crosses the celestial equator from North to South at \\(\\Upsilon\\) — so \\(\\Upsilon\\) is the <strong>descending node</strong>, and the <strong>ascending node</strong> lies opposite it at:</p>
<p>$$ \\mathbf{\\Omega = 180^\\circ} \\quad (12^{\\text{h}}) $$</p>
<p>In the right spherical triangle formed by \\(\\Upsilon\\) (\\(0^\\circ, 0^\\circ\\)), Altair (\\(\\alpha, \\delta\\)), and Altair's equatorial foot (\\(\\alpha, 0^\\circ\\)), the equatorial leg has length \\(360^\\circ - \\alpha = 62.25^\\circ\\), the declination leg is \\(\\delta = 8.85^\\circ\\), and the angle at \\(\\Upsilon\\) is the inclination \\(i\\). Using the right-triangle tangent relation \\(\\tan i = \\frac{\\tan\\delta}{\\sin(360^\\circ - \\alpha)} = \\frac{\\tan\\delta}{-\\sin\\alpha}\\):</p>
<p>$$ i = \\arctan\\!\\left(\\frac{\\tan 8.85^\\circ}{\\sin 62.25^\\circ}\\right) = \\arctan(0.17599) = \\mathbf{9.98^\\circ} $$</p>
<p><strong>Part (c): Angular Separation Between Incoming and Outgoing Trajectories</strong></p>
<p>In the polar conic equation \\(r = \\frac{p}{1 + e\\cos(\\phi - \\phi_0)}\\), the asymptotes occur where \\(r \\to \\infty \\implies \\cos(\\phi - \\phi_0) = -\\frac{1}{e}\\):</p>
<p>$$ \\phi_{\\text{asym}} = \\phi_0 \\pm \\arccos\\!\\left(-\\frac{1}{1.415}\\right) = \\phi_0 \\pm 135.0^\\circ $$</p>
<p>Thus the total heliocentric angle swept from incoming to outgoing asymptote is \\(\\mathbf{\\Delta\\phi = 270^\\circ}\\) (equivalently, since \\(e \\approx \\sqrt{2}\\) is a rectangular hyperbola, the acute deflection/angle between incoming and outgoing rays is \\(\\mathbf{90^\\circ}\\); both \\(270^\\circ\\) and \\(90^\\circ\\) are accepted).</p>
<p><strong>Part (d): Argument of Periapsis \\(\\omega\\)</strong></p>
<p>The incoming radiant (Altair) lies at great-circle angular distance \\(\\omega_{\\text{in}}\\) along the orbit measured from the ascending node \\((180^\\circ, 0^\\circ)\\). By the spherical law of cosines from \\((180^\\circ, 0^\\circ)\\) to Altair \\((297.75^\\circ, +8.85^\\circ)\\):</p>
<p>$$ \\cos\\omega_{\\text{in}} = \\cos\\delta\\cos(\\alpha - 180^\\circ) = \\cos(8.85^\\circ)\\cos(117.75^\\circ) = -0.46005 \\implies \\omega_{\\text{in}} = 117.39^\\circ \\approx 117^\\circ $$</p>
<p>Since periapsis lies \\(135.0^\\circ\\) past the incoming asymptote along the comet's direction of motion:</p>
<p>$$ \\omega = \\omega_{\\text{in}} + 135.0^\\circ = 117.39^\\circ + 134.97^\\circ = \\mathbf{252.4^\\circ} \\approx \\mathbf{252^\\circ} $$</p>
<p><strong>Part (e): Exit Equatorial Coordinates \\((\\alpha_X, \\delta_X)\\)</strong></p>
<p>The outgoing asymptote lies at argument of latitude \\(\\omega_X = \\omega_{\\text{in}} + 270.0^\\circ = 387.33^\\circ \\equiv 27.33^\\circ\\) past the ascending node (back in the northern hemisphere). Applying the right spherical triangle relations from the ascending node \\(\\Omega = 180^\\circ\\):</p>
<p>$$ \\sin\\delta_X = \\sin\\omega_X \\sin i = \\sin(27.33^\\circ)\\sin(9.98^\\circ) = 0.07958 \\implies \\mathbf{\\delta_X = +4^\\circ 34'} $$</p>
<p>$$ \\cos(\\alpha_X - 180^\\circ) = \\frac{\\cos\\omega_X}{\\cos\\delta_X} = \\frac{\\cos(27.33^\\circ)}{\\cos(4.56^\\circ)} = 0.89116 \\implies \\alpha_X = 180^\\circ + 26.98^\\circ = 206.98^\\circ = \\mathbf{13^{\\text{h}} 48^{\\text{m}}} $$</p>
<p><strong>Part (f): Heliocentric Proper Motion Components \\((\\mu_\\alpha, \\mu_\\delta)\\) at the Descending Node</strong></p>
<p><em>(Audit note: Although the prompt mentions the ecliptic plane, the official USAAAO solution evaluates the crossing at the descending node of the equatorial reference plane used throughout parts b–e, where the argument of latitude is \\(180^\\circ\\).)</em> At the descending node, the true anomaly is \\(\\nu = 180^\\circ - \\omega = -72.36^\\circ\\), so the heliocentric distance is:</p>
<p>$$ r_{\\text{desc}} = \\frac{p}{1 + e\\cos(180^\\circ - \\omega)} = \\frac{1.4975 \\times 10^{11}\\text{ m}}{1 + 1.4149\\cos(-72.36^\\circ)} = 1.048 \\times 10^{11}\\text{ m} $$</p>
<p>By conservation of specific angular momentum \\(v_{\\perp} r_{\\text{desc}} = v_\\infty b\\):</p>
<p>$$ v_{\\perp} = \\frac{v_\\infty b}{r_{\\text{desc}}} = \\frac{(29{,}800)(1.496 \\times 10^{11})}{1.048 \\times 10^{11}} = 42{,}533\\text{ m/s} \\approx 42{,}500\\text{ m/s} $$</p>
<p>Therefore the magnitude of the heliocentric angular velocity (proper motion) is:</p>
<p>$$ |\\vec{\\mu}| = \\frac{v_{\\perp}}{r_{\\text{desc}}} = \\frac{42{,}533}{1.048 \\times 10^{11}} = 4.058 \\times 10^{-7}\\text{ rad/s} $$</p>
<p>At the descending node (\\(\\delta = 0^\\circ\\)), the comet moves eastward and southward at inclination \\(i = 9.98^\\circ\\) below the celestial equator, so:</p>
<p>$$ \\mathbf{\\mu_\\alpha = |\\vec{\\mu}|\\cos i = 4.00 \\times 10^{-7}\\text{ rad/s} = 0.082''/\\text{s}} $$
$$ \\mathbf{\\mu_\\delta = -|\\vec{\\mu}|\\sin i = -7.03 \\times 10^{-8}\\text{ rad/s} = -0.015''/\\text{s}} $$</p>`
    },
    {
        uniqueId: "p9_usaaao_nao_2023",
        id: "P9",
        competition: "USAAAO",
        year: 2023,
        round: "NAO / Second Round",
        format: "free-response",
        module: "T1",
        moduleName: "Positional Astronomy and Celestial Mechanics",
        difficultyClass: "hard",
        icon: "fire",
        difficultyText: "9.4 / 10.0",
        title: "Finding Friends: Celestial Navigation & Minimum Zenith Distance by Fast Boat (Long Q3)",
        description: `<p><span class="nao-points-tag">[Long Q3 · 55 points]</span> <em>Finding Friends</em></p>
<p>In the future, Earth is perfectly spherical and completely covered with water. Sailor Andrew is on a boat initially positioned at the equator in such a way that \\(\\gamma\\), the vernal equinox, is directly overhead. He observes a star \\(\\chi\\) with right ascension and declination \\((\\alpha, \\delta) = (15^\\circ, 10^\\circ)\\). He wants to chase \\(\\chi\\), and he needs your help. You may assume:</p>
<ul>
<li>\\(R_\\oplus\\) is Earth's radius (same as the current day value).</li>
<li>\\(\\omega = 2\\pi/(24\\text{ hrs})\\) is Earth's angular frequency.</li>
<li>His boat is very fast; its maximum speed is \\(|v| = \\omega R_\\oplus / 4\\).</li>
<li>The vernal equinox \\(\\gamma\\) has celestial coordinates \\((0^\\circ, 0^\\circ)\\), and \\((\\alpha, \\delta) = (15^\\circ, 10^\\circ)\\).</li>
</ul>
<p class="nao-subpart"><strong>(a) (2 points)</strong> Calculate the angular distance between \\(\\gamma\\) and \\(\\chi\\). Express your answer in degrees.</p>
<p>In his starting position, \\(\\chi\\) is somewhere above his horizon. As he sails to different parts of the planet and time passes, \\(\\chi\\) moves around his night sky. He wants to sail his boat in order to get \\(\\chi\\) as close to his zenith as possible. To make sure he is as efficient as possible, he wants to make a few calculations first.</p>
<p class="nao-subpart"><strong>(b) (2 points)</strong> If he does not move his boat from his starting position, calculate the minimum zenith distance that \\(\\chi\\) reaches. Express your answer in degrees. <em>(Note: zenith distance is defined as the angular distance to the zenith.)</em></p>
<p>Now, he considers what would happen if he sails straight north at all times.</p>
<p class="nao-subpart"><strong>(c) (3 points)</strong> Starting from his initial position when \\(\\gamma\\) is overhead, he directs his boat straight north and starts sailing with speed \\(|v|\\). Does \\(\\chi\\) first cross his north–south meridian or east–west meridian (prime vertical)? Briefly explain why this is the case.</p>
<p class="nao-subpart"><strong>(d) (3 points)</strong> Calculate the zenith distance of \\(\\chi\\) when it first crosses his north–south meridian. Express your answer in degrees.</p>
<p class="nao-subpart"><strong>(e) (15 points)</strong> Calculate the zenith distance of \\(\\chi\\) when it first crosses his east–west meridian. Express your answer in degrees.</p>
<p>Let \\(X\\) be the point in his trajectory (in the celestial sphere) at which \\(\\chi\\) reaches its minimum zenith distance, and \\(N\\) be the north celestial pole. Note that \\(X\\) is a point on the celestial sphere, and not Earth.</p>
<p class="nao-subpart"><strong>(f) (6 points)</strong> Argue that \\(\\angle N\\gamma X + \\angle \\chi X N \\approx \\pi/2\\), where both angles are spherical angles. Then, calculate \\(\\angle \\chi X N\\). Express your answer in degrees. <em>(Note: For this part only, you may assume that the declination of \\(X\\) is small, hence the approximation.)</em></p>
<p class="nao-subpart"><strong>(g) (15 points)</strong> Calculate the minimum zenith distance that \\(\\chi\\) reaches. Express your answer in degrees. <em>(You may no longer assume that the declination of \\(X\\) is small, though you may use \\(\\angle \\chi X N\\) from part (f). You are given that the right ascension of \\(X\\) is within \\(\\alpha \\pm 2^\\circ\\). Note that his trajectory on the celestial sphere is not necessarily a great circle.)</em></p>
<p>He is not satisfied with these results. He feels there should be an optimal way to get \\(\\chi\\) directly overhead, as fast as possible. Help him figure out the fastest way to get \\(\\chi\\) to his zenith.</p>
<p class="nao-subpart"><strong>(h) (2 points)</strong> Given that he is allowed to maneuver his boat however he wants throughout the duration of his journey, and that he starts from his initial position with \\(\\gamma\\) overhead, show that \\(\\chi\\) cannot be at his zenith the first time it culminates (crosses his north–south meridian).</p>
<p class="nao-subpart"><strong>(i) (7 points)</strong> Let \\(t\\) be the fastest time he can get \\(\\chi\\) to his zenith. Compute the quantity \\((t - 20\\text{ hrs})\\), in seconds.</p>`,
        solutionHtml: `<p style="color: var(--text-muted); font-style: italic; margin-bottom: 16px;">Concept: Mapping a moving observer's zenith track onto the celestial sphere, spherical law of cosines &amp; four-parts formula, iterative root-finding, and time-optimal great-circle interception on a rotating sphere.</p>
<p><strong>Part (a): Angular Distance Between \\(\\gamma\\) and \\(\\chi\\)</strong></p>
<p>Applying the spherical law of cosines to \\(\\triangle N\\gamma\\chi\\) (with \\(N\\gamma = 90^\\circ\\), \\(N\\chi = 90^\\circ - \\delta\\), and \\(\\angle\\gamma N\\chi = \\alpha\\)):</p>
<p>$$ \\cos d = \\cos\\delta\\cos\\alpha = \\cos 10^\\circ \\cos 15^\\circ = 0.95125 \\implies d = \\mathbf{17.96^\\circ} $$</p>
<p><strong>Part (b): Stationary Minimum Zenith Distance</strong></p>
<p>Remaining on the equator (\\(\\phi = 0^\\circ\\)), Andrew's zenith sweeps along the celestial equator (\\(\\delta_Z = 0^\\circ\\)). Minimum zenith distance occurs when \\(\\chi\\) crosses his meridian (same right ascension \\(\\alpha\\)), where the angular separation is simply \\(\\mathbf{\\delta = 10^\\circ}\\).</p>
<p><strong>Part (c): Meridian vs. Prime Vertical (East–West) Crossing Order</strong></p>
<p>Sailing due North at speed \\(|v| = \\frac{\\omega R_\\oplus}{4}\\), Andrew's latitude increases at rate \\(\\frac{\\omega}{4}\\) while Earth's rotation carries his zenith eastward in right ascension at rate \\(\\omega\\). Hence at time \\(t\\), his zenith's celestial coordinates are \\((\\omega t,\\, \\omega t / 4)\\). When his zenith reaches the star's right ascension \\(\\omega t = \\alpha = 15^\\circ\\) (north–south meridian transit), his zenith's declination is only \\(\\frac{\\alpha}{4} = 3.75^\\circ < \\delta = 10^\\circ\\), so \\(\\chi\\) is still north of his zenith. Therefore, \\(\\chi\\) crosses his <strong>north–south meridian first</strong>.</p>
<p><strong>Part (d): Zenith Distance at First North–South Meridian Crossing</strong></p>
<p>At \\(\\omega t = \\alpha = 15^\\circ\\), both Andrew's zenith and \\(\\chi\\) share the same right ascension, so the zenith distance is their declination difference:</p>
<p>$$ z_{\\text{NS}} = \\delta - \\frac{\\alpha}{4} = 10^\\circ - 3.75^\\circ = \\mathbf{6.25^\\circ} $$</p>
<p><strong>Part (e): Zenith Distance at First East–West Meridian (Prime Vertical) Crossing</strong></p>
<div style="text-align: center; margin: 16px 0;"><img src="assets/img/USAAAO_NAO_2023/P9_fig1_USAAAO_NAO_2023.jpeg" class="problem-diagram" onclick="window.openImageModal(this)" alt="Celestial sphere diagram showing Andrew's zenith trajectory (red), star chi, prime vertical great circle through D and chi intersecting equator at A, and equatorial projections B and C"></div>
<p>Let \\(D = (\\omega t, \\omega t/4)\\) be Andrew's zenith when \\(\\chi\\) crosses his prime vertical (east–west meridian). By definition, the great circle \\(\\Gamma\\) through \\(D\\) and \\(\\chi\\) is perpendicular to the local meridian \\(ND\\), so \\(\\angle N D \\chi = 90^\\circ\\). Therefore \\(D\\) is the northernmost apex of \\(\\Gamma\\), and \\(\\Gamma\\) intersects the celestial equator at point \\(A\\) with \\(DA = CA = 90^\\circ\\) (where \\(B, C\\) are the equatorial feet of \\(\\chi, D\\)). Thus \\(AB = 90^\\circ - (\\omega t - \\alpha)\\), \\(\\chi B = \\delta\\), and \\(DC = \\omega t/4\\).</p>
<p>Equating \\(\\tan\\varepsilon\\) (where \\(\\varepsilon = \\angle\\chi AB = \\angle DAC\\)) in right spherical triangles \\(\\triangle\\chi AB\\) and \\(\\triangle DAC\\):</p>
<p>$$ \\tan\\varepsilon = \\frac{\\tan\\delta}{\\sin(90^\\circ - (\\omega t - \\alpha))} = \\frac{\\tan(\\omega t/4)}{\\sin 90^\\circ} \\implies \\tan\\delta = \\cos(\\omega t - \\alpha)\\tan\\!\\left(\\frac{\\omega t}{4}\\right) $$</p>
<p>Rewriting as a fixed-point iteration \\(\\omega t = 4\\arctan\\!\\left(\\frac{\\tan 10^\\circ}{\\cos(\\omega t - 15^\\circ)}\\right)\\) quickly converges to \\(\\omega t = 46.97^\\circ\\) (so \\(\\omega t/4 = 11.74^\\circ\\)). Applying the spherical law of cosines to \\(\\triangle N\\chi D\\):</p>
<p>$$ \\chi D = \\arccos\\!\\left[\\sin\\delta\\sin\\!\\left(\\frac{\\omega t}{4}\\right) + \\cos(\\omega t - \\alpha)\\cos\\delta\\cos\\!\\left(\\frac{\\omega t}{4}\\right)\\right] = \\mathbf{31.42^\\circ} $$</p>
<p><strong>Part (f): Angle \\(\\angle\\chi X N\\) at Closest Approach</strong></p>
<p>In the small-declination flat-sky approximation near the equator, Andrew's trajectory \\((\\omega t, \\omega t/4)\\) is locally a straight line making small slope \\(\\frac{1}{4}\\) with the equator. At the point of closest approach \\(X\\), the arc \\(\\chi X\\) is perpendicular to the trajectory (\\(\\angle\\chi X\\gamma = 90^\\circ\\)). Let \\(X'\\) be the equatorial foot of \\(X\\) and \\(\\beta = \\angle\\chi X N\\). Along meridian \\(NXX'\\):</p>
<p>$$ \\angle\\chi X N + \\angle\\chi X\\gamma + \\angle\\gamma X X' = 180^\\circ \\implies \\angle\\gamma X X' = 90^\\circ - \\beta $$</p>
<p>Because \\(\\triangle X X' \\gamma\\) is small and nearly planar with right angle at \\(X'\\), \\(\\angle\\gamma X X' + \\angle X\\gamma X' \\approx 90^\\circ \\implies \\angle X\\gamma X' \\approx \\beta\\). Since \\(\\angle N\\gamma X' = 90^\\circ\\), we immediately obtain \\(\\angle N\\gamma X + \\beta \\approx 90^\\circ = \\frac{\\pi}{2}\\). From the right triangle leg ratio \\(\\frac{X X'}{\\gamma X'} = \\frac{\\omega t / 4}{\\omega t} = \\frac{1}{4}\\):</p>
<p>$$ \\beta = \\angle\\chi X N \\approx \\arctan\\!\\left(\\frac{1}{4}\\right) \\approx \\mathbf{14.04^\\circ} \\quad (\\mathbf{14^\\circ}) $$</p>
<p><strong>Part (g): Minimum Zenith Distance Along the Due-North Path</strong></p>
<p>In spherical triangle \\(\\triangle N X \\chi\\), we have sides \\(N\\chi = 90^\\circ - \\delta\\) and \\(NX = 90^\\circ - \\frac{\\omega t}{4}\\), enclosed angle \\(\\angle X N \\chi = \\omega t - \\alpha\\), and angle \\(\\angle N X \\chi = \\beta \\approx 14.04^\\circ\\). Applying the spherical four-parts formula:</p>
<p>$$ \\cos\\!\\left(90^\\circ - \\frac{\\omega t}{4}\\right)\\cos(\\omega t - \\alpha) = \\sin\\!\\left(90^\\circ - \\frac{\\omega t}{4}\\right)\\cot(90^\\circ - \\delta) - \\sin(\\omega t - \\alpha)\\cot\\beta $$
$$ \\sin\\!\\left(\\frac{\\omega t}{4}\\right)\\cos(\\omega t - \\alpha) = \\cos\\!\\left(\\frac{\\omega t}{4}\\right)\\tan\\delta - \\sin(\\omega t - \\alpha)\\cot\\beta $$</p>
<p>Solving numerically inside the given bracket \\(\\omega t \\in [13^\\circ, 17^\\circ]\\) yields \\(\\omega t \\approx 16.49^\\circ\\) (official key with \\(\\beta = 14^\\circ\\): \\(16.45^\\circ\\)). Finally, by the spherical law of sines in \\(\\triangle N X \\chi\\) (or directly via the law of cosines):</p>
<p>$$ \\chi X = \\arcsin\\!\\left(\\frac{\\cos\\delta\\sin(\\omega t - \\alpha)}{\\sin\\beta}\\right) = \\mathbf{6.06^\\circ} $$</p>
<p><em>(Direct calculus minimization of \\(\\chi X(\\omega t)\\) on the exact curve \\((\\omega t, \\omega t/4)\\) likewise gives \\(\\omega t = 16.494^\\circ\\) and \\(\\chi X_{\\min} = 6.060^\\circ\\)!)</em></p>
<p><strong>Part (h): Impossibility of Reaching \\(\\chi\\) at First Culmination</strong></p>
<p>To put \\(\\chi\\) directly at his zenith, Andrew must simultaneously reach latitude \\(\\phi = \\delta = 10^\\circ\\) and right ascension \\(\\alpha = 15^\\circ\\). Even sailing straight North at maximum speed \\(v/R_\\oplus = \\omega/4\\), the minimum time to reach latitude \\(\\delta\\) is:</p>
<p>$$ t_{\\text{lat, min}} = \\frac{\\delta}{\\omega/4} = \\frac{4\\delta}{\\omega} = \\frac{40^\\circ}{\\omega} $$</p>
<p>Conversely, even sailing straight West at full speed to delay culmination as much as possible, his zenith advances eastward at net angular rate \\(\\omega - \\frac{\\omega}{4} = \\frac{3}{4}\\omega\\), so the <em>maximum</em> time until first culmination is:</p>
<p>$$ t_{\\text{culm, max}} = \\frac{\\alpha}{3\\omega/4} = \\frac{4\\alpha}{3\\omega} = \\frac{20^\\circ}{\\omega} $$</p>
<p>Since \\(t_{\\text{culm, max}} = \\frac{20^\\circ}{\\omega} < \\frac{40^\\circ}{\\omega} = t_{\\text{lat, min}}\\), first culmination always occurs long before Andrew can reach latitude \\(10^\\circ\\). Hence \\(\\chi\\) <strong>cannot</strong> be at his zenith on its first culmination.</p>
<p><strong>Part (i): Fastest Time \\(t\\) to Place \\(\\chi\\) Directly Overhead</strong></p>
<p>Because Andrew misses the first transit, his fastest interception occurs on the <em>next</em> rotation (near \\(24\\text{ hrs}\\), shortened by sailing westward). After time \\(t\\), Earth's rotation has advanced the initial zenith's RA by \\(\\omega t\\), so Andrew must sail to an Earth point \\(Y\\) at latitude \\(\\delta = 10^\\circ\\) and eastward longitude shift \\(\\Delta\\lambda = \\alpha - \\omega t\\) (modulo \\(360^\\circ\\), i.e., westward by \\(\\omega t - \\alpha\\)). The shortest surface route is a great circle of angular length \\(\\frac{\\omega t}{4}\\) (sailing at full speed \\(|v| = \\omega R_\\oplus/4\\)).</p>
<p>Applying the spherical law of cosines to \\(\\triangle N \\gamma Y\\) on Earth:</p>
<p>$$ \\cos\\!\\left(\\frac{\\omega t}{4}\\right) = \\cos\\delta\\cos(\\alpha - \\omega t) \\implies \\omega t = 4\\arccos\\big(\\cos 10^\\circ \\cos(\\omega t - 15^\\circ)\\big) $$</p>
<p>Starting near \\(t = 20\\text{ hrs}\\) (\\(\\omega t = 300^\\circ\\), where \\(\\cos 75^\\circ = 0.25882\\) and \\(\\cos 10^\\circ \\cos 285^\\circ = 0.25489\\)), solving numerically yields:</p>
<p>$$ \\omega t = 300.1889^\\circ \\implies t = \\frac{300.1889^\\circ}{15^\\circ/\\text{hr}} = 20.012597\\text{ hrs} $$</p>
<p>Therefore:</p>
<p>$$ t - 20\\text{ hrs} = (0.012597\\text{ hrs})(3600\\text{ s/hr}) \\approx \\mathbf{45.4\\text{ s}} \\quad (\\text{official key rounding } \\omega t \\approx 300.2^\\circ: \\mathbf{48\\text{ s}}) $$</p>`
    }
];
