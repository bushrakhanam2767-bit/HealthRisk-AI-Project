class ClinicalNLPProcessor:
    def __init__(self):
        # Bimariyon ke keywords aur unke ICD-10 codes ka map (Dictionary)
        self.medical_knowledge_base = {
            "heart attack": "I21.9",
            "myocardial infarction": "I21.9",
            "diabetes": "E11.9",
            "high blood sugar": "E11.9",
            "lung cancer": "C34.1",
            "malignant neoplasm of bronchus": "C34.1"
        }
        print("🤖 Clinical NLP Processor Engine Loaded Successfully!")

    def extract_icd10_codes(self, doctor_notes):
        """Doctor ki report (text) me se bimari aur ICD-10 code dhoondna"""
        notes_lower = doctor_notes.lower()
        extracted_conditions = []

        for condition, icd_code in self.medical_knowledge_base.items():
            if condition in notes_lower:
                extracted_conditions.append({
                    "Detected_Condition": condition.title(),
                    "ICD10_Code": icd_code
                })
        
        return extracted_conditions

if __name__ == "__main__":
    nlp_engine = ClinicalNLPProcessor()
    
    # Doctor ki sample report text format me
    sample_report = (
        "Patient presented with severe chest pain. "
        "ECG changes confirm acute myocardial infarction. "
        "History also reveals type 2 diabetes for past 5 years."
    )
    
    print("\n📝 --- Doctor's Raw Clinical Notes ---")
    print(sample_report)
    
    # AI Engine chalana text par
    results = nlp_engine.extract_icd10_codes(sample_report)
    
    print("\n🔍 --- AI Extracted Medical Insights ---")
    if results:
        for match in results:
            print(f"✅ Found: {match['Detected_Condition']} -> ICD-10 Code: {match['ICD10_Code']}")
    else:
        print("❌ No matching chronic conditions found in the notes.")