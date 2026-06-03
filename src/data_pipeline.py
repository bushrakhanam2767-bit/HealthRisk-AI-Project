import pandas as pd
import numpy as np

class HealthRiskDataPipeline:
    def __init__(self):
        print("🏥 HealthRisk AI Data Pipeline Initialized Successfully!")
        
    def process_icd10_codes(self, df, code_column):
        """ICD-10 codes ko Chapter aur Block me split karne ke liye"""
        df['ICD_Chapter'] = df[code_column].str[0] # Pehla letter (e.g., 'I')
        df['ICD_Block'] = df[code_column].str[0:3] # Pehle 3 characters (e.g., 'I21')
        return df

    def calculate_hcc_score(self, df, age_col, gender_col, icd_block_col):
        """Patient ke disease aur profile ke hisab se Risk Score calculate karna"""
        risk_scores = []
        for idx, row in df.iterrows():
            score = 0.0
            
            # Age factor
            if row[age_col] > 65:
                score += 0.35
            else:
                score += 0.15
                
            # Gender factor
            if row[gender_col].upper() == 'F':
                score += 0.10
            else:
                score += 0.12
                
            # Disease Block factor (HCC weights)
            disease_block = row[icd_block_col]
            if disease_block == 'I21':   # Heart Attack
                score += 0.95
            elif disease_block == 'E11': # Type 2 Diabetes
                score += 0.55
            elif disease_block == 'C34': # Lung Cancer
                score += 1.45
            else:
                score += 0.20 # Default chronic base risk
            risk_scores.append(round(score, 3))
            
        df['HCC_Risk_Score'] = risk_scores
        return df

if __name__ == "__main__":
    pipeline = HealthRiskDataPipeline()
    
    # Simulation Data (Sample Patients)
    sample_patients = pd.DataFrame({
        'Patient_ID': [101, 102, 103],
        'Age': [70, 42, 58],
        'Gender': ['F', 'M', 'F'],
        'ICD10_Code': ['I21.9', 'E11.9', 'C34.1']
    })
    
    # Pipeline execute karna
    df_with_chapters = pipeline.process_icd10_codes(sample_patients, 'ICD10_Code')
    final_output = pipeline.calculate_hcc_score(df_with_chapters, 'Age', 'Gender', 'ICD_Block')
    
    print("\n📊 --- Processed Patient Risk Data ---")
    print(final_output)