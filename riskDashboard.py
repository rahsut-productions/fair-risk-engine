import numpy as np

"""
This program simulates the Single Loss Expectancy (SLE) and Annual Loss Expectancy (ALE) for the risk of a 
zero-day vulnerbility toward an organization. The below example assumes the costs for a large sized company (FAANG).

Creator: Tushar Passi

"""

totalPrimaryLoss = 0
totalSecondaryLoss = 0

totalPrimaryLoss = 0
totalSecondaryLoss = 0

# Helper function to sample from BetaPERT
def sample_betapert(low, mode, high, size):
    # Standard PERT conversion to Beta parameters
    shape_a = 1 + 4 * (mode - low) / (high - low) # alpha calculation
    shape_b = 1 + 4 * (high - mode) / (high - low) # beta calculation
    # Sample from standard Beta (0 to 1) and scale to [low, high]
    samples = np.random.beta(shape_a, shape_b, size)
    return low + samples * (high - low)

def betaDist(mean, stdDev, size):
    variance = stdDev**2
    shape_a = mean*((mean*(1-mean))/(variance) - 1) # alpha calculation
    shape_b = (1-mean)*((mean*(1-mean)/variance) - 1) # beta calculation
    samples = np.random.beta(shape_a, shape_b, size)
    return samples

# Step-by-Step Monte Carlo Execution
# Step A: Sample 10,000 mean attack rates (Lambdas) from BetaPERT
sampled_lambdas = sample_betapert(O, M, P, size=n_trials)

# Step B: Sample discrete threat event counts from Poisson using those Lambdas
threat_events = np.random.poisson(lam=sampled_lambdas)

# Step C: Sample vulnerability probabilities from Beta(alpha, beta)
vulnerability_probs = betaDist(mean, stdDev, size=n_trials)

# Step D: Calculate ARO = LEF = TEF x Vulnerability
# simulatedAROs is an array of AROs (e.g., n_trials = 10000 means 10000 simulated years of ARO)
simulatedAROs = threat_events * vulnerability_probs

# we take the mean of the ARO as the average of what our annual rate of occurence should be on average, so that we
# can calculate an ALE
aro = np.mean(simulatedAROs)

# Single Loss Expectancy = Loss Magnitude = Primary Loss + Secondary Loss
for key, value in primaryLosses.items():
    totalPrimaryLoss += value

for key, value in secondaryLosses.items():
    totalSecondaryLoss += value
    
sle = totalPrimaryLoss + totalSecondaryLoss

ale = sle * aro
ale = round(ale, 2) # round the value to two cents

# the code below is for calculating the confidence level
lower_bound_90 = np.percentile(simulatedAROs, 5)   # 5% of outcomes fall below this
upper_bound_90 = np.percentile(simulatedAROs, 95)  # 5% of outcomes fall above this

# 4. View Results
print(f"Single Loss Expectancy (SLE): ${sle}")
print(f"Annualized Loss Expectancy (ALE): ${ale} ")
print(f"90% Prediction Confidence Interval : [{lower_bound_90:.4f}, {upper_bound_90:.4f}] breaches/year")
