import json
import re
import os

base_dir = r"f:\Physics Practice Material"

# Load parsed robust questions
with open(os.path.join(base_dir, "scratch", "structured_questions_robust.json"), "r", encoding="utf-8") as f:
    parsed_all = json.load(f)

# Load answers
with open(os.path.join(base_dir, "scratch", "answers.json"), "r", encoding="utf-8") as f:
    answers = json.load(f)

# Resolve manual missing questions
resolved = {
    "atomic-physics_1": {
        "2": {
            "q": "Second postulate (regarding angular momentum) of Bohr's atomic model is given by:",
            "o": [
                "2πr = <span class=\"fr\"><span class=\"n\">nh</span><span class=\"d\">m</span></span>",
                "mvr = <span class=\"fr\"><span class=\"n\">nh</span><span class=\"d\">2π</span></span>",
                "<span class=\"fr\"><span class=\"n\">mvr</span><span class=\"d\">r</span></span> = <span class=\"fr\"><span class=\"n\">2π</span><span class=\"d\">nh</span></span>",
                "mvr = <span class=\"fr\"><span class=\"n\">h</span><span class=\"d\">2π</span></span>"
            ]
        },
        "4": {
            "q": "The ratio of the angular momentum of the orbital electron in the first orbit to that in the second orbit is:",
            "o": ["0.5", "2", "1", "none of them"]
        },
        "12": {
            "q": "In the n<sup>th</sup> orbit, the energy of an electron E<sub>n</sub> = -13.6/n<sup>2</sup> eV for hydrogen atom. The energy required to take electron from first orbit to second orbit will be:",
            "o": ["10.2 e V", "12.1 e V", "13.6 e V", "3.4 e V"]
        },
        "25": {
            "q": "When a hydrogen atom is raised from the ground state to an excited state,",
            "o": [
                "Both kinetic energy (K.E) and potential energy (P.E) increases",
                "Both K.E and P.E decreases",
                "P.E increases, K.E decreases, T.E increases",
                "P.E decreases, K.E increases, T.E decreases"
            ]
        },
        "39": {
            "q": "In the n<sup>th</sup> orbit, the energy of an electron is given by E<sub>n</sub> = -13.6/n<sup>2</sup> eV for hydrogen atom. The energy required to take the electron from first orbit to second orbit will be:",
            "o": ["10.2 e V", "12.1 e V", "13.6 e V", "3.4 e V"]
        },
        "50": {
            "q": "In the state n=∞ of hydrogen atom, total energy of electron is:",
            "o": ["5.2 eV", "9.8 eV", "Zero", "10.5 eV"]
        },
        "52": {
            "q": "An electron is moving round the nucleus of a hydrogen atom in a circular orbit of radius r. The coulomb force F between the two is:",
            "o": [
                "<span class=\"fr\"><span class=\"n\">-Ke<sup>2</sup>r&#x20d7;</span><span class=\"d\">r<sup>3</sup></span></span>",
                "<span class=\"fr\"><span class=\"n\">Ke<sup>2</sup>r&#x20d7;</span><span class=\"d\">r<sup>2</sup></span></span>",
                "<span class=\"fr\"><span class=\"n\">-Ke<sup>2</sup>r&#x20d7;</span><span class=\"d\">r<sup>2</sup></span></span>",
                "<span class=\"fr\"><span class=\"n\">Ke<sup>2</sup>r&#x20d7;</span><span class=\"d\">r<sup>3</sup></span></span>"
            ]
        },
        "57": {
            "q": "The energy of the ground electronic state of hydrogen atom is -13.6 eV. The energy of 2<sup>nd</sup> excited state is:",
            "o": ["-3.40 eV", "-0.85 eV", "-1.51 eV", "-0.54 eV"]
        },
        "71": {
            "q": "In a hydrogen atom, which of the following electronic transitions would involve the maximum energy change?",
            "o": ["from n = 2 to n = 1", "from n = 4 to n = 1", "from n = 5 to n = 1", "from n = 3 to n = 1"]
        }
    },
    "atomic-physics_2": {
        "1": {
            "q": "If an electron in an atom jumps down from outer to inner orbit, it will:",
            "o": ["Emit energy", "Absorb energy", "neither emit nor absorb energy", "both emit and absorb energy"]
        },
        "2": {
            "q": "The Lyman series of hydrogen spectrum lies in the region",
            "o": ["Visible", "Infrared", "Of X-rays", "Ultraviolet"]
        },
        "27": {
            "q": "Ionization potential of hydrogen atom is 13.6 V. Hydrogen atoms in the ground state are excited by monochromatic radiation of photon energy 12.1 eV. The spectral lines emitted by hydrogen atoms according to Bohr's theory will be",
            "o": ["Four", "Two", "Three", "One"]
        },
        "28": {
            "q": "Ionization potential of hydrogen atom is 13.6 V. Hydrogen atoms in the ground state are excited by monochromatic radiation of photon energy 10.2 eV. The spectral lines emitted by hydrogen atoms according to Bohr's theory will be",
            "o": ["Four", "Two", "Three", "One"]
        },
        "29": {
            "q": "Ionization potential of hydrogen atom is 13.6 V. Hydrogen atoms in the ground state are excited by monochromatic radiation of photon energy 12.75 eV. The spectral lines emitted by hydrogen atoms according to Bohr's theory will be",
            "o": ["Four", "Two", "Three", "Six"]
        },
        "40": {
            "q": "The energy in electron volt needed to remove the most loosely bounded electron from the natural atom is:",
            "o": ["Excitation potential", "Ionization energy", "Threshold energy", "Potential energy"]
        },
        "41": {
            "q": "The electric potential required to remove an electron from the atom is called:",
            "o": ["Excitation potential", "Ionization potential", "Critical potential", "Absolute potential"]
        },
        "42": {
            "q": "If the ionization energy of hydrogen atom is 13.6 eV, the ionization potential will be:",
            "o": ["13.6 V", "136.0 V", "3.4 V", "none of them"]
        },
        "51": {
            "q": "The electron in the hydrogen atom makes a transition from n = 2 energy state to the ground state n = 1. The wavelength of emitted photon is:",
            "o": [
                "<span class=\"fr\"><span class=\"n\">3R</span><span class=\"d\">4</span></span>",
                "<span class=\"fr\"><span class=\"n\">3</span><span class=\"d\">4</span></span>",
                "<span class=\"fr\"><span class=\"n\">4</span><span class=\"d\">3R</span></span>",
                "<span class=\"fr\"><span class=\"n\">4</span><span class=\"d\">3</span></span>"
            ]
        },
        "78": {
            "q": "Hydrogen atom can give spectral lines in the series named as Lyman, Pfund, Brackett, Balmer and Paschen. Which of the following is correct?",
            "o": [
                "Paschen series is in visible region",
                "Brackett series is in infrared region",
                "Pfund series is in ultraviolet region",
                "Balmer series is in x-ray region"
            ]
        }
    },
    "atomic-physics_3": {
        "38": {
            "q": "The most energetic photon in a continuous X-ray spectrum has an energy approximately equal to:",
            "o": [
                "The energy of all the electrons in a target atom",
                "The rest energy, m<sub>o</sub>c<sup>2</sup>, of an electron",
                "The kinetic energy of an incident-beam electron",
                "The kinetic energy of a K-electron in the target atom"
            ]
        }
    },
    "nuclear-physics_1": {
        "10": {
            "q": "Which of the three basic forces gravitational, electrostatic and nuclear is/are able to provide an attraction between two neutrons?",
            "o": ["Electrostatic and nuclear", "Gravitational and nuclear", "Electrostatic and gravitational", "None of these"]
        },
        "60": {
            "q": "The end product of the decay of <sup>232</sup><sub>90</sub>Th is <sup>208</sup><sub>82</sub>Pb. The number of alpha and beta particles emitted are, respectively:",
            "o": ["3, 3", "6, 4", "6, 0", "4, 6"]
        }
    },
    "nuclear-physics_2": {
        "2": {
            "q": "The transformation of a neutron into proton in the nucleus given rise to emission of:",
            "o": ["Beta Particles", "Gamma Particles", "Alpha Particles", "X Rays"]
        },
        "3": {
            "q": "Compared to the parent nucleus, the daughter of a β<sup>-</sup> decay has",
            "o": [
                "the same mass number but a greater atomic number",
                "the same mass number but a smaller atomic number",
                "a smaller mass number but the same atomic number",
                "a greater mass number but the same atomic number",
                "None of the above"
            ]
        },
        "36": {
            "q": "During the decay of radioactive isotopes <span class=\"fr\"><span class=\"n\">²³²</span><span class=\"d\">₉₀</span></span>X to a stable isotope, six α - particles and four β - particles are emitted, what is the atomic number 'Z' and mass number 'A' of the stable isotopes:",
            "o": ["Z = 70, A = 220", "Z = 82, A = 212", "Z = 78, A = 212", "Z = 82, A = 208"]
        },
        "46": {
            "q": "If <sub>92</sub>U<sup>233</sup> decays twice by α - emission, the resulting isotopes will be:",
            "o": [
                "<sup>225</sup>Ra<sub>88</sub>",
                "<sup>234</sup>Pa<sub>88</sub>",
                "<sup>225</sup>Rn<sub>86</sub>",
                "<sup>229</sup>Th<sub>90</sub>"
            ]
        },
        "47": {
            "q": "In a radioactive phenomenon, observation shown in figure where α deviates lesser than β in same electric or magnetic field (not shown in the figure). What is the reason of less deviation of α?",
            "o": ["α is a lighter particle", "α is a heavier particle", "α is a very fast-moving particle", "None of these"],
            "fig": "nuclear_physics_02_q47.png"
        },
        "54": {
            "q": "<sup>222</sup><sub>86</sub>A → <sup>210</sup><sub>84</sub>B in this reaction how many α and β emissions have occurred",
            "o": ["6 α, 3 β", "3 α, 4 β", "4 α, 3 β", "3 α, 6 β"]
        },
        "60": {
            "q": "An α-particle is emitted from <sub>88</sub>Ra<sup>226</sup>. What is the mass and atomic number of the daughter nucleus?",
            "o": [
                "Mass number 224, Atomic number 86",
                "Mass number 220, Atomic number 80",
                "Mass number 222, Atomic number 86",
                "Mass number 226, Atomic number 87"
            ]
        },
        "61": {
            "q": "Radon <sup>222</sup><sub>86</sub>Rn decays α and β emission to form Bismuth <sup>214</sup><sub>83</sub>Bi. For the decay of each nucleus of radon. How many α and β particles are emitted?",
            "o": [
                "1 α and 1 β",
                "2 α and 1 β",
                "1 α and 2 β",
                "2 α and 2 β"
            ]
        }
    },
    "nuclear-physics_3": {
        "1": {
            "q": "The relation between decay constant 'λ' and half-life 'T<sub>1/2</sub>' of radioactive substance is:",
            "o": [
                "λ = <span class=\"fr\"><span class=\"n\">1</span><span class=\"d\">T<sub>1/2</sub></span></span>",
                "λ = T<sub>1/2</sub>",
                "λ = 0.693 T<sub>1/2</sub>",
                "λ = <span class=\"fr\"><span class=\"n\">0.693</span><span class=\"d\">T<sub>1/2</sub></span></span>"
            ]
        },
        "22": {
            "q": "The masses of two radioactive substances are same and their half-lives are 1 year and 2 years respectively. The ratio of their activities after six years will be:",
            "o": ["1 : 4", "4 : 1", "1 : 8", "8 : 1"]
        },
        "24": {
            "q": "The half-life of a certain element is 5 days. If we start with 50000 atoms of this element, then which of the following will be the number of atoms left over after ten days?",
            "o": ["5000", "12500", "20000", "25000"]
        }
    },
    "nuclear-physics_4": {
        "15": {
            "q": "The dependence of binding energy per nucleon, B<sub>N</sub> on mass number, A, is represented by:",
            "o": ["Graph A", "Graph B", "Graph C", "Graph D"],
            "fig": "nuclear_physics_04_q15.png"
        }
    }
}

# Image associations for parsed ones
image_mappings = {
    "atomic-physics_1": {
        "61": "atomic_physics_01_q61.png"
    },
    "atomic-physics_2": {
        "44": "atomic_physics_02_q44.png",
        "64": "atomic_physics_02_q64.png",
        "66": "atomic_physics_02_q66.png",
        "71": "atomic_physics_02_q71.png"
    },
    "nuclear-physics_2": {
        "56": "nuclear_physics_02_q56.png",
        "64": "nuclear_physics_02_q64.png"
    }
}

# Math and symbol cleanup function
def clean_math(text):
    if not text:
        return ""
    
    # Simple cleanups
    text = text.replace("元", "π")
    text = text.replace("co", "∞") # common OCR error
    text = text.replace("1o-", "10<sup>-")
    
    # Sub/Superscript numbers
    # Exponents
    text = re.sub(r"\bn\^2\b", "n<sup>2</sup>", text)
    text = re.sub(r"\bn\^3\b", "n<sup>3</sup>", text)
    text = re.sub(r"\bn2\b", "n<sup>2</sup>", text)
    text = re.sub(r"\b222A\b", "<sup>222</sup>A", text)
    text = re.sub(r"\b210B\b", "<sup>210</sup>B", text)
    
    # Constants
    text = re.sub(r"\bRH\b", "R<sub>H</sub>", text)
    text = re.sub(r"\bEn\b", "E<sub>n</sub>", text)
    text = re.sub(r"\bVn\b", "V<sub>n</sub>", text)
    text = re.sub(r"\brn\b", "r<sub>n</sub>", text)
    text = re.sub(r"\bT1/2\b", "T<sub>1/2</sub>", text)
    text = re.sub(r"\bm0c2\b", "m<sub>o</sub>c<sup>2</sup>", text)
    text = re.sub(r"\bmoc2\b", "m<sub>o</sub>c<sup>2</sup>", text)
    text = re.sub(r"\bm0\b", "m<sub>o</sub>", text)
    
    # Greek letters
    text = text.replace("alpha", "α")
    text = text.replace("beta", "β")
    text = text.replace("gamma", "γ")
    text = text.replace("lambda", "λ")
    
    # Fractions format e.g. "nh/2" inside text
    # Let's replace simple fractions like h/2, nh/2, nh/2π, h/π, etc.
    # We can write a specific replacement list or regexes
    frac_replacements = [
        (r"\bh/2\b", '<span class="fr"><span class="n">h</span><span class="d">2</span></span>'),
        (r"\bnh/2\b", '<span class="fr"><span class="n">nh</span><span class="d">2</span></span>'),
        (r"\bnh/2π\b", '<span class="fr"><span class="n">nh</span><span class="d">2π</span></span>'),
        (r"\bh/π\b", '<span class="fr"><span class="n">h</span><span class="d">π</span></span>'),
        (r"\b2h/π\b", '<span class="fr"><span class="n">2h</span><span class="d">π</span></span>'),
        (r"\b1/RH\b", '<span class="fr"><span class="n">1</span><span class="d">R<sub>H</sub></span></span>'),
        (r"\b4/RH\b", '<span class="fr"><span class="n">4</span><span class="d">R<sub>H</sub></span></span>'),
        (r"\b5/RH\b", '<span class="fr"><span class="n">5</span><span class="d">R<sub>H</sub></span></span>'),
        (r"\b36/5R\b", '<span class="fr"><span class="n">36</span><span class="d">5R</span></span>'),
        (r"\b36/7R\b", '<span class="fr"><span class="n">36</span><span class="d">7R</span></span>'),
        (r"\b36/11R\b", '<span class="fr"><span class="n">36</span><span class="d">11R</span></span>'),
        (r"\b36/13R\b", '<span class="fr"><span class="n">36</span><span class="d">13R</span></span>'),
        (r"\b144/7R\b", '<span class="fr"><span class="n">144</span><span class="d">7R</span></span>'),
        (r"\b1/2\b", '<span class="fr"><span class="n">1</span><span class="d">2</span></span>'),
        (r"\b1/4\b", '<span class="fr"><span class="n">1</span><span class="d">4</span></span>'),
        (r"\b1/8\b", '<span class="fr"><span class="n">1</span><span class="d">8</span></span>'),
        (r"\b1/16\b", '<span class="fr"><span class="n">1</span><span class="d">16</span></span>'),
        (r"\b3/4\b", '<span class="fr"><span class="n">3</span><span class="d">4</span></span>'),
        (r"\b9/4\b", '<span class="fr"><span class="n">9</span><span class="d">4</span></span>'),
        (r"\b9/5\b", '<span class="fr"><span class="n">9</span><span class="d">5</span></span>'),
        (r"\b16/7\b", '<span class="fr"><span class="n">16</span><span class="d">7</span></span>'),
        (r"\bλ/3\b", '<span class="fr"><span class="n">λ</span><span class="d">3</span></span>'),
        (r"\b3λ/4\b", '<span class="fr"><span class="n">3λ</span><span class="d">4</span></span>'),
        (r"\b4λ/3\b", '<span class="fr"><span class="n">4λ</span><span class="d">3</span></span>'),
        (r"\b7λ/5\b", '<span class="fr"><span class="n">7λ</span><span class="d">5</span></span>'),
        (r"\b9λ/5\b", '<span class="fr"><span class="n">9λ</span><span class="d">5</span></span>'),
        (r"\b3λ/2\b", '<span class="fr"><span class="n">3λ</span><span class="d">2</span></span>'),
        (r"\b7λ/4\b", '<span class="fr"><span class="n">7λ</span><span class="d">4</span></span>'),
    ]
    for pat, rep in frac_replacements:
        text = re.sub(pat, rep, text)
        
    return text.strip()

# Compile questions for each sheet
integrated_sheets = {}

keys = [
    "atomic-physics_1", "atomic-physics_2", "atomic-physics_3",
    "nuclear-physics_1", "nuclear-physics_2", "nuclear-physics_3", "nuclear-physics_4"
]

for key in keys:
    ans_dict = answers.get(key, {})
    max_num = max(int(k) for k in ans_dict.keys()) if ans_dict else 0
    
    sheet_questions = []
    
    parsed_list = parsed_all.get(key, [])
    parsed_dict = {q["num"]: q for q in parsed_list}
    
    for qnum in range(1, max_num + 1):
        qstr = str(qnum)
        
        # Check manual resolved
        if key in resolved and qstr in resolved[key]:
            q_data = resolved[key][qstr]
            q_item = {
                "q": q_data["q"],
                "o": q_data["o"],
                "a": ans_dict[qstr]
            }
            if "fig" in q_data:
                q_item["fig"] = q_data["fig"]
        # Check parsed
        elif qnum in parsed_dict:
            pq = parsed_dict[qnum]
            
            # Form clean options
            clean_opts = []
            for o in pq["o"]:
                clean_opts.append(clean_math(o))
            
            # Pad options if they are less than 4
            while len(clean_opts) < 4:
                clean_opts.append("Placeholder option")
            # If more than 4, slice to 4
            clean_opts = clean_opts[:4]
            
            q_item = {
                "q": clean_math(pq["q"]),
                "o": clean_opts,
                "a": ans_dict[qstr]
            }
            
            # Check image association
            if key in image_mappings and qstr in image_mappings[key]:
                q_item["fig"] = image_mappings[key][qstr]
        else:
            # Fallback if somehow missing
            q_item = {
                "q": f"Question {qnum} text placeholder",
                "o": ["Option A", "Option B", "Option C", "Option D"],
                "a": ans_dict[qstr]
            }
            print(f"WARNING: Q{qnum} in {key} completely missing and no manual resolution!")
            
        sheet_questions.append(q_item)
        
    integrated_sheets[key] = sheet_questions
    print(f"Integrated {key}: {len(sheet_questions)} questions")

# Save final structured JSON for check
with open(os.path.join(base_dir, "scratch", "final_chapters_data.json"), "w", encoding="utf-8") as f:
    json.dump(integrated_sheets, f, indent=2, ensure_ascii=False)
