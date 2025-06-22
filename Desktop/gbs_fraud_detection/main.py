#!/usr/bin/env python3
"""
Main script for the Hybrid Fraud Detection System
"""

import os
import sys
import argparse
from pathlib import Path

# Add src to path
sys.path.append('src')

# Import the hybrid detector
import src.true_hybrid_detector as thd
TrueHybridFraudDetector = thd.TrueHybridFraudDetector
import pandas as pd

def setup_directories():
    """Create necessary directories"""
    directories = [
        'data/raw', 'data/processed', 'data/synthetic',
        'models/saved_models', 'models/checkpoints',
        'notebooks', 'tests'
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
    print("✓ Directories created successfully!")

def test_hybrid_system():
    """Test the hybrid fraud detection system"""
    print("Testing hybrid fraud detection system...")
    
    # Initialize detector
    detector = TrueHybridFraudDetector()
    
    # Get system info
    info = detector.get_system_info()
    print(f"✓ System initialized:")
    print(f"   ML Model Loaded: {info['ml_model_loaded']}")
    print(f"   ML Weight: {info['ml_weight']}")
    print(f"   Rule Weight: {info['rule_weight']}")
    print(f"   Detection Method: {info['detection_method']}")
    
    # Test with sample data
    try:
        df = pd.read_csv('data/test/test_data.csv')
        sample = df.sample(n=3, random_state=42)
        
        print(f"\n🧪 Testing with 3 sample transactions...")
        print("-" * 50)
        
        for idx, row in sample.iterrows():
            transaction = {
                "user_id": str(row['user_id']),
                "amount": float(row['amount']),
                "merchant_category": str(row['merchant_category']),
                "city": str(row['city']),
                "device_type": str(row['device_type']),
                "payment_method": str(row['payment_method']),
                "hour_of_day": int(row['hour_of_day']),
                "timestamp": str(row['timestamp'])
            }
            
            result = detector.detect_fraud(transaction['user_id'], transaction)
            
            print(f"\n🔍 Transaction {idx}:")
            print(f"   Amount: ${transaction['amount']:,.2f}")
            print(f"   Category: {transaction['merchant_category']}")
            print(f"   Time: {transaction['hour_of_day']}:00")
            print(f"   Actual Fraud: {'Yes' if bool(row['is_fraud']) else 'No'}")
            print(f"   Risk Level: {result['risk_level']}")
            print(f"   Hybrid Score: {result['risk_score']:.3f}")
            print(f"   Action: {'Block' if result['block_transaction'] else 'Review' if result['requires_verification'] else 'Approve'}")
            
            if result.get('reasons'):
                print(f"   Reasons: {', '.join(result['reasons'])}")
        
        print(f"\n✓ Hybrid system testing completed!")
        
    except Exception as e:
        print(f"❌ Error testing hybrid system: {e}")

def run_api_server():
    """Run the API server"""
    print("Starting API server...")
    try:
        from api_server import app
        print("✓ API server imported successfully")
        print("🌐 Server will start on http://localhost:5000")
        print("📊 Available endpoints:")
        print("  - GET  /health - Health check")
        print("  - POST /detect_fraud - Detect fraud for a transaction")
        print("  - GET  /user_history/<user_id> - Get user transaction history")
        print("  - POST /add_transaction - Add transaction to history")
        print("  - GET  /stats - Get system statistics")
        
        # Note: To actually start the server, run: python api_server.py
        print("\n💡 To start the server, run: python api_server.py")
        
    except Exception as e:
        print(f"❌ Error with API server: {e}")

def main():
    parser = argparse.ArgumentParser(description='Hybrid Fraud Detection System')
    parser.add_argument('--mode', choices=['all', 'test', 'api', 'setup'], 
                       default='all', help='What to run')
    
    args = parser.parse_args()
    
    print("🚀 Starting Hybrid Fraud Detection System")
    print("="*50)
    
    # Setup
    if args.mode in ['all', 'setup']:
        setup_directories()
    
    # Test system
    if args.mode in ['all', 'test']:
        test_hybrid_system()
    
    # API server info
    if args.mode in ['all', 'api']:
        run_api_server()
    
    print("\n🎉 System setup completed successfully!")
    print("\nNext steps:")
    print("1. Run comprehensive tests: python test_hybrid_system.py")
    print("2. Start API server: python api_server.py")
    print("3. Test API endpoints with: python api_client_example.py")

if __name__ == "__main__":
    main()