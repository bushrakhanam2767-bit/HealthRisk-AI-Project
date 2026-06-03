class HealthCostEstimator:
    def __init__(self):
        # Har ICD-10 block ka ek estimated treatment cost (INR me)
        self.cost_mapping = {
            "I21": 250000,  # Heart Attack Treatment Cost
            "E11": 45000,   # Diabetes Management Cost
            "C34": 500000   # Cancer Treatment Base Cost
        }
        print("💰 Financial Cost Estimator Module Loaded Successfully!")

    def estimate_patient_cost(self, icd_block, hcc_risk_score):
        """Risk score aur disease ke hisab se estimated cost nikalna"""
        base_cost = self.cost_mapping.get(icd_block, 20000) # Default chronic cost
        
        # Agar risk score zyada hai, toh treatment cost multiplier badh jayega
        if hcc_risk_score > 1.2:
            final_cost = base_cost * 1.3  # 30% extra cost due to high risk
        elif hcc_risk_score > 0.7:
            final_cost = base_cost * 1.1  # 10% extra cost
        else:
            final_cost = base_cost
            
        return round(final_cost, 2)

if __name__ == "__main__":
    estimator = HealthCostEstimator()
    
    # Simulation Data (Ek sample patient test karne ke liye)
    test_patient = {
        "Name": "Patient ABC",
        "ICD_Block": "I21",        # Heart Attack
        "HCC_Risk_Score": 1.40     # High Risk
    }
    
    print(f"\n📈 Calculating Estimated Cost for: {test_patient['Name']}")
    
    estimated_bill = estimator.estimate_patient_cost(
        test_patient["ICD_Block"], 
        test_patient["HCC_Risk_Score"]
    )
    
    print("\n💵 --- Financial Estimation Results ---")
    print(f"🔹 Disease Block: {test_patient['ICD_Block']}")
    print(f"🔹 Risk Profile Score: {test_patient['HCC_Risk_Score']}")
    print(f"💳 Estimated Treatment Cost: ₹{estimated_bill:,.2f}")