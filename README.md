
# 🌌 Random Walk Diffusion and Entropy Evolution

This project simulates diffusion of many particles on a 2D grid and computes **Shannon entropy** as the system evolves toward equilibrium.

---

## 📂 Code Structure
- **main.py** → random walker simulator + entropy calculator.

---

## 🔑 Important Variables
- `M` → number of particles  
- `N` → number of steps per particle  
- `I` → grid dimension (I × I cells)  
- `Time_track` → time steps at which entropy is measured  

---

## ⚙️ How to Interact
1. Open **main.py**  
2. Change `M`, `N`, and `I` to explore different densities and resolutions.  
3. Run:
   ```bash
   python main.py

---

## 🧠 Physical/Statistical Intuition

* Particles diffuse randomly → distribution becomes uniform over time.
* Shannon entropy is computed as:

  $$
  S = - \sum_i p_i \ln p_i
  $$

  where \$p\_i\$ is the probability of particles in cell *i*.
* Entropy increases as the system approaches equilibrium → numerical illustration of the **Second Law of Thermodynamics**.

---

## 🧮 Numerical Models

* **2D random walk**
* **Histogram probability distribution**
* **Shannon entropy calculation**

