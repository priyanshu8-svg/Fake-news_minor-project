"""
Quick test script for Fake News Detection API
Run this after starting the server with: uvicorn main:app --reload
"""
import requests
import json
import sys

BASE_URL = "http://127.0.0.1:8000"

def print_section(title):
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)

def test_root():
    """Test 1: Root endpoint"""
    print_section("Test 1: Root Endpoint")
    try:
        response = requests.get(f"{BASE_URL}/")
        print("✓ Success!")
        print(json.dumps(response.json(), indent=2))
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        print("Make sure the server is running: uvicorn main:app --reload")
        return False

def test_text_detection():
    """Test 2: Text fake news detection"""
    print_section("Test 2: Text Detection")
    try:
        # Test with suspicious headline (likely fake)
        response = requests.post(
            f"{BASE_URL}/api/detect/text",
            json={
                "headline": "SHOCKING: Doctors HATE this one trick!",
                "body_text": "You won't believe what happens next! Click here now to discover the amazing secret that doctors don't want you to know! This is a guaranteed way to lose weight fast!"
            }
        )
        print("✓ Success!")
        result = response.json()
        print(f"Prediction: {result.get('prediction', 'Unknown')}")
        print(f"Confidence: {result.get('confidence', 0):.2f}")
        print(f"Fake Score: {result.get('fake_score', 0):.2f}")
        print(f"Real Score: {result.get('real_score', 0):.2f}")
        if result.get('important_tokens'):
            print(f"\nTop Important Tokens:")
            for token, score in result['important_tokens'][:5]:
                print(f"  - {token}: {score:.2f}")
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

def test_text_detection_real():
    """Test 3: Text detection with real news"""
    print_section("Test 3: Text Detection (Real News)")
    try:
        response = requests.post(
            f"{BASE_URL}/api/detect/text",
            json={
                "headline": "New Study Shows Benefits of Regular Exercise",
                "body_text": "A recent study published in the Journal of Health Sciences found that regular exercise has significant benefits for cardiovascular health. The research involved 10,000 participants over five years and was conducted by leading medical institutions."
            }
        )
        print("✓ Success!")
        result = response.json()
        print(f"Prediction: {result.get('prediction', 'Unknown')}")
        print(f"Confidence: {result.get('confidence', 0):.2f}")
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

def test_source_credibility():
    """Test 4: Source credibility"""
    print_section("Test 4: Source Credibility")
    try:
        # Test with trusted source
        response = requests.post(
            f"{BASE_URL}/api/detect/full",
            data={
                "headline": "Test headline",
                "body_text": "Test body text",
                "source_url": "https://bbc.com/news/article"
            }
        )
        print("✓ Success!")
        result = response.json()
        if 'source_credibility' in result:
            cred = result['source_credibility']
            print(f"Domain: {cred.get('domain', 'Unknown')}")
            print(f"Score: {cred.get('score', 0):.2f}")
            print(f"Level: {cred.get('level', 'Unknown')}")
            print(f"Message: {cred.get('message', '')}")
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

def test_full_analysis():
    """Test 5: Full analysis"""
    print_section("Test 5: Full Analysis (All Modules)")
    try:
        response = requests.post(
            f"{BASE_URL}/api/detect/full",
            data={
                "headline": "Breaking: Major scientific discovery announced",
                "body_text": "Scientists from leading universities have announced a major breakthrough in renewable energy technology. The research, published in Nature, shows promising results for sustainable energy solutions.",
                "source_url": "https://bbc.com/news/science"
            }
        )
        print("✓ Success!")
        result = response.json()
        
        # Text detection
        if 'text_detection' in result:
            print(f"\n📝 Text Detection:")
            print(f"   Prediction: {result['text_detection'].get('prediction', 'Unknown')}")
            print(f"   Confidence: {result['text_detection'].get('confidence', 0):.2f}")
        
        # Source credibility
        if 'source_credibility' in result:
            print(f"\n🌐 Source Credibility:")
            print(f"   Score: {result['source_credibility'].get('score', 0):.2f}")
            print(f"   Domain: {result['source_credibility'].get('domain', 'Unknown')}")
        
        # Final decision
        if 'final_decision' in result:
            print(f"\n🎯 Final Decision:")
            final = result['final_decision']
            print(f"   Verdict: {final.get('verdict', 'Unknown')}")
            print(f"   Credibility Score: {final.get('overall_credibility_score', 0):.2f}")
            print(f"   Confidence: {final.get('confidence', 0):.2f}")
        
        # XAI Explanation
        if 'xai_explanation' in result:
            print(f"\n🔍 XAI Explanation:")
            xai = result['xai_explanation']
            print(f"   Summary: {xai.get('summary', 'N/A')}")
        
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    print("\n" + "="*60)
    print("  FAKE NEWS DETECTION API - TEST SUITE")
    print("="*60)
    print("\nMake sure the server is running:")
    print("  uvicorn main:app --reload")
    print("\nPress Enter to start testing...")
    input()
    
    results = []
    
    # Run tests
    results.append(("Root Endpoint", test_root()))
    results.append(("Text Detection (Fake)", test_text_detection()))
    results.append(("Text Detection (Real)", test_text_detection_real()))
    results.append(("Source Credibility", test_source_credibility()))
    results.append(("Full Analysis", test_full_analysis()))
    
    # Summary
    print_section("Test Summary")
    passed = sum(1 for _, result in results if result)
    total = len(results)
    print(f"Tests Passed: {passed}/{total}")
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"  {status} - {name}")
    
    if passed == total:
        print("\n🎉 All tests passed!")
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Check the errors above.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\nUnexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


