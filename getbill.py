import os
import urllib.request
import re

def download_mepco_bill(reference_number):
    # Endpoint to query the bill
    url = f"https://bill.pitc.com.pk/mepcobill/search?ref={reference_number}"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
    }
    
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req) as response:
            html = response.read().decode('utf-8')
            
            # Find the PDF link inside the response HTML
            pdf_match = re.search(r'href="([^"]+\.pdf)"', html, re.IGNORECASE)
            
            if pdf_match:
                pdf_url = pdf_match.group(1)
                
                # Handle relative URLs
                if not pdf_url.startswith('http'):
                    pdf_url = f"https://bill.pitc.com.pk{pdf_url}"
                
                # Download and save the PDF file
                file_name = f"mepco_bill_{reference_number}.pdf"
                pdf_req = urllib.request.Request(pdf_url, headers=headers)
                
                with urllib.request.urlopen(pdf_req) as pdf_res, open(file_name, 'wb') as f:
                    f.write(pdf_res.read())
                    
                print(f"Success! Saved bill to {file_name}")
            else:
                print("HTML fetched, but no direct PDF link was found. Web structure may have changed.")

    except Exception as e:
        print(f"Error fetching bill: {e}")

if __name__ == "__main__":
    ref_number = "07152271156627"
    download_mepco_bill(ref_number)
