from pprint import pprint
import xmltodict


with open("xml_file.xml", "r") as file:
    xml_string: str = file.read()

    xml_dict: dict = xmltodict.parse(xml_string)
    pprint(xml_dict)
    xml_dict['soapenv:Envelope']['soapenv:Body']['myg:GetAccountMovementsRequestIo']['myg:accountMovementFilterIo']['myg:accountCurrencyCode'] = 'USD'
    del xml_dict['soapenv:Envelope']['soapenv:Body']['myg:GetAccountMovementsRequestIo']['myg:accountMovementFilterIo']['myg:pager']
    xml_dict['soapenv:Envelope']['soapenv:Body']['myg:GetAccountMovementsRequestIo']['myg:accountMovementFilterIo']['myg:address'] = "Shevchenka Avenue, 13A"
    pprint(xml_dict)

    modified_xml_string: str = xmltodict.unparse(xml_dict)

with open("modified_xml_file.xml", "w") as file:
    file.write(modified_xml_string)