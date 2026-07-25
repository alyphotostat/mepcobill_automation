import urllib.request

def download_mepco_bill(reference_number):
    url = f"https://bill.pitc.com.pk/mepcobill/search?ref={reference_number}"
    try:
        response = urllib.request.urlopen(url)
        html = response.read().decode('utf-8')
        # Here you will need to parse the HTML to extract bill data
        # or get the direct PDF link
        print("Bill found!")
    except Exception as e:
        print(f"Error: {e}")

# Enter your reference number here
ref_number = "07152271156627"
download_mepco_bill(ref_number)
