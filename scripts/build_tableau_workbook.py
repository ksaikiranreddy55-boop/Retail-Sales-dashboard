import os
import zipfile
import xml.etree.ElementTree as ET
from xml.dom import minidom

def build_tableau_twb():
    os.makedirs("tableau", exist_ok=True)
    twb_path = os.path.join("tableau", "retail_sales_dashboard.twb")
    twbx_path = os.path.join("tableau", "retail_sales_dashboard.twbx")
    csv_path = os.path.join("data", "retail_sales.csv")

    root = ET.Element('workbook', {
        'original-version': '18.1',
        'source-build': '2023.2.0 (20232.23.0612.0430)',
        'version': '18.1',
        'xmlns:user': 'http://www.tableausoftware.com/xml/user'
    })

    # Preferences
    ET.SubElement(root, 'preferences')

    # Datasources
    datasources = ET.SubElement(root, 'datasources')
    ds = ET.SubElement(datasources, 'datasource', {
        'caption': 'Retail Sales Cleaned',
        'inline': 'true',
        'name': 'federated.retail_sales',
        'version': '18.1'
    })

    conn = ET.SubElement(ds, 'connection', {'class': 'federated'})
    named_conns = ET.SubElement(conn, 'named-connections')
    nconn = ET.SubElement(named_conns, 'named-connection', {'caption': 'retail_sales', 'name': 'textscan.retail_sales'})
    text_conn = ET.SubElement(nconn, 'connection', {
        'class': 'textscan',
        'directory': '../data',
        'filename': 'retail_sales.csv',
        'password': '',
        'server': ''
    })

    cols = [
        ('Order ID', 'string', 'dimension'),
        ('Order Date', 'date', 'dimension'),
        ('Ship Date', 'date', 'dimension'),
        ('Ship Mode', 'string', 'dimension'),
        ('Customer ID', 'string', 'dimension'),
        ('Customer Name', 'string', 'dimension'),
        ('Customer Segment', 'string', 'dimension'),
        ('Country', 'string', 'dimension'),
        ('City', 'string', 'dimension'),
        ('State', 'string', 'dimension'),
        ('Postal Code', 'string', 'dimension'),
        ('Region', 'string', 'dimension'),
        ('Product ID', 'string', 'dimension'),
        ('Category', 'string', 'dimension'),
        ('Sub-Category', 'string', 'dimension'),
        ('Product Name', 'string', 'dimension'),
        ('Sales', 'real', 'measure'),
        ('Quantity', 'integer', 'measure'),
        ('Discount', 'real', 'measure'),
        ('Profit', 'real', 'measure'),
        ('Cost Price', 'real', 'measure'),
        ('Unit Cost', 'real', 'measure'),
        ('Profit Margin %', 'real', 'measure'),
        ('Fulfillment Days', 'integer', 'measure'),
        ('Profit Status', 'string', 'dimension'),
        ('Discount Tier', 'string', 'dimension')
    ]

    for col_name, data_type, role in cols:
        ET.SubElement(ds, 'column', {
            'caption': col_name,
            'datatype': data_type,
            'name': f'[{col_name}]',
            'role': role,
            'type': 'nominal' if role == 'dimension' else 'quantitative'
        })

    # Add Custom Tableau Calculated Fields
    # 1. Calculated Field: Profit Margin % = SUM([Profit]) / SUM([Sales])
    calc_pm = ET.SubElement(ds, 'column', {
        'caption': 'Calc Profit Margin %',
        'datatype': 'real',
        'name': '[Calculated_Profit_Margin]',
        'role': 'measure',
        'type': 'quantitative'
    })
    ET.SubElement(calc_pm, 'calculation', {
        'class': 'tableau',
        'formula': 'SUM([Profit]) / SUM([Sales])'
    })

    # 2. Calculated Field: Average Order Value = SUM([Sales]) / COUNTD([Order ID])
    calc_aov = ET.SubElement(ds, 'column', {
        'caption': 'Calc Average Order Value',
        'datatype': 'real',
        'name': '[Calculated_AOV]',
        'role': 'measure',
        'type': 'quantitative'
    })
    ET.SubElement(calc_aov, 'calculation', {
        'class': 'tableau',
        'formula': 'SUM([Sales]) / COUNTD([Order ID])'
    })

    # Worksheets
    worksheets = ET.SubElement(root, 'worksheets')
    ws_list = [
        'KPI Cards',
        'Monthly Sales & Profit Trend',
        'Regional Sales & Profit',
        'Category & Sub-Category Matrix',
        'Sales vs Profit Scatter',
        'Customer Segment Performance'
    ]

    for ws_name in ws_list:
        ws = ET.SubElement(worksheets, 'worksheet', {'name': ws_name})
        table = ET.SubElement(ws, 'table')
        view = ET.SubElement(table, 'view')
        ET.SubElement(view, 'datasources')

    # Dashboards
    dashboards = ET.SubElement(root, 'dashboards')
    db = ET.SubElement(dashboards, 'dashboard', {'name': 'Retail Sales Performance Dashboard'})
    ET.SubElement(db, 'style')
    zones = ET.SubElement(db, 'zones')

    # Pretty format XML
    raw_xml = ET.tostring(root, encoding='utf-8')
    parsed_xml = minidom.parseString(raw_xml)
    pretty_xml = parsed_xml.toprettyxml(indent='  ')

    with open(twb_path, 'w', encoding='utf-8') as f:
        f.write(pretty_xml)

    print(f"Tableau Workbook (.twb) XML created successfully at {twb_path}")

    # Build Packaged Tableau Workbook (.twbx)
    with zipfile.ZipFile(twbx_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        zipf.write(twb_path, arcname='retail_sales_dashboard.twb')
        if os.path.exists(csv_path):
            zipf.write(csv_path, arcname='data/retail_sales.csv')

    print(f"Tableau Packaged Workbook (.twbx) created successfully at {twbx_path}")

if __name__ == "__main__":
    build_tableau_twb()
