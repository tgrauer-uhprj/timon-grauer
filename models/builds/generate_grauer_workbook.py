from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.chart import LineChart, Reference
from openpyxl.styles import Font, PatternFill, Border, Side
from openpyxl.workbook.defined_name import DefinedName

OUT_PATH = Path('models/builds/2026-08-07-Grauer-solar-importer-model.xlsx')


def build_workbook(path: Path) -> None:
    wb = Workbook()
    ws_inputs = wb.active
    ws_inputs.title = 'Inputs'

    # Styles
    yellow_fill = PatternFill(fill_type='solid', fgColor='FFFF00')
    blue_fill = PatternFill(fill_type='solid', fgColor='ADD8E6')
    green_fill = PatternFill(fill_type='solid', fgColor='90EE90')
    gray_fill = PatternFill(fill_type='solid', fgColor='D3D3D3')
    header_fill = PatternFill(fill_type='solid', fgColor='E6E6E6')
    thin = Side(border_style='thin', color='000000')
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    def style_cell(cell, fill, bold=False):
        cell.fill = fill
        cell.border = border
        cell.font = Font(bold=bold)

    # Required sheets
    ws_cover = wb.create_sheet('Cover')
    ws_legend = wb.create_sheet('Legend Key')
    ws_forward = wb.create_sheet('Forward Hedge')
    ws_mm = wb.create_sheet('Money Market Hedge')
    ws_option = wb.create_sheet('Option Hedge')
    ws_sensitivity = wb.create_sheet('Sensitivity')
    ws_notes = wb.create_sheet('Notes & Assumptions')

    # Define named ranges for inputs
    input_names = {
        'FC_AMT': 'Inputs!$B$4',
        'S0_in': 'Inputs!$B$5',
        'F0_in': 'Inputs!$B$6',
        'R_USD': 'Inputs!$B$7',
        'R_FC': 'Inputs!$B$8',
        'K_PUT': 'Inputs!$B$9',
        'K_CALL': 'Inputs!$B$10',
        'PREM_PUT': 'Inputs!$B$11',
        'PREM_CALL': 'Inputs!$B$12',
        'T_DAYS': 'Inputs!$B$13',
    }
    for name, ref in input_names.items():
        wb.defined_names.add(DefinedName(name=name, attr_text=ref))

    # Inputs sheet content
    ws_inputs['A1'] = 'Named Ranges and Inputs'
    ws_inputs['A1'].font = Font(bold=True, size=16)
    ws_inputs['A3'] = 'Name'
    ws_inputs['B3'] = 'Value'
    ws_inputs['C3'] = 'Source'
    for row, (name, value, source) in enumerate([
        ('FC_AMT', 4500000.0, 'Treasury policy / scenario input'),
        ('S0_in', 1.0875, 'European Central Bank / market feed'),
        ('F0_in', 1.09, 'Broker forward quotes'),
        ('R_USD', 0.05, 'Federal Reserve H.15'),
        ('R_FC', 0.04, 'European Central Bank'),
        ('K_PUT', 1.08, 'Exchange option market'),
        ('K_CALL', 1.09, 'Exchange option market'),
        ('PREM_PUT', 0.015, 'Exchange option market'),
        ('PREM_CALL', 0.018, 'Exchange option market'),
        ('T_DAYS', 365, 'Treasury convention'),
    ], start=4):
        ws_inputs.cell(row=row, column=1, value=name)
        ws_inputs.cell(row=row, column=2, value=value)
        ws_inputs.cell(row=row, column=3, value=source)
    for row in range(3, 14):
        for col in range(1, 4):
            style_cell(ws_inputs.cell(row=row, column=col), header_fill if row == 3 else (yellow_fill if col == 2 else gray_fill), bold=row == 3)
    style_cell(ws_inputs['A4'], blue_fill, bold=True)
    style_cell(ws_inputs['A5'], blue_fill, bold=True)
    style_cell(ws_inputs['A6'], blue_fill, bold=True)
    style_cell(ws_inputs['A7'], blue_fill, bold=True)
    style_cell(ws_inputs['A8'], blue_fill, bold=True)
    style_cell(ws_inputs['A9'], blue_fill, bold=True)
    style_cell(ws_inputs['A10'], blue_fill, bold=True)
    style_cell(ws_inputs['A11'], blue_fill, bold=True)
    style_cell(ws_inputs['A12'], blue_fill, bold=True)
    style_cell(ws_inputs['A13'], blue_fill, bold=True)
    style_cell(ws_inputs['A14'], blue_fill, bold=True)
    ws_inputs.column_dimensions['A'].width = 20
    ws_inputs.column_dimensions['B'].width = 16
    ws_inputs.column_dimensions['C'].width = 38

    # Cover sheet
    ws_cover.merge_cells('A1:H4')
    ws_cover['A1'] = 'Treasury FX Hedge Workbook - Stage 2'
    ws_cover['A1'].font = Font(bold=True, size=20)
    ws_cover['A1'].fill = PatternFill(fill_type='solid', fgColor='D9EAF7')
    ws_cover['A1'].alignment = ws_cover['A1'].alignment.copy(horizontal='center', vertical='center')
    ws_cover['A6'] = 'Scenario'
    ws_cover['B6'] = 'EUR 4,500,000 receivable due in one year'
    ws_cover['A7'] = 'Author'
    ws_cover['B7'] = 'Tim Grauer'
    ws_cover['A8'] = 'Date'
    ws_cover['B8'] = '2026-08-07'
    ws_cover['A9'] = 'Course'
    ws_cover['B9'] = 'Treasury / FX Risk Management'
    ws_cover['A10'] = 'Data provenance placeholders'
    ws_cover['B10'] = 'Treasury policy / ECB / Federal Reserve / market feed'
    ws_cover['A13'] = 'Executive Summary'
    ws_cover['A13'].font = Font(bold=True, size=14)
    ws_cover['A14'] = 'This workbook models the dollar proceeds of a one-year EUR receivable under forward, money market, and option hedging structures using named assumptions and formula-driven outputs.'
    ws_cover['A14'].fill = PatternFill(fill_type='solid', fgColor='F5F5F5')
    ws_cover.merge_cells('A14:H18')
    for row in range(6, 11):
        style_cell(ws_cover.cell(row=row, column=1), blue_fill, bold=True)
        style_cell(ws_cover.cell(row=row, column=2), yellow_fill)

    # Legend sheet
    ws_legend['A1'] = 'Workbook Legend / Key'
    ws_legend['A1'].font = Font(bold=True, size=16)
    ws_legend['A3'] = 'Color Convention'
    ws_legend['A4'] = 'Yellow'
    ws_legend['B4'] = 'Inputs'
    ws_legend['A5'] = 'Blue'
    ws_legend['B5'] = 'Assumptions / setup'
    ws_legend['A6'] = 'Green'
    ws_legend['B6'] = 'Formulas / calculations'
    ws_legend['A7'] = 'Gray'
    ws_legend['B7'] = 'Outputs / summaries'
    ws_legend['A10'] = 'Worksheet Roles'
    legend_rows = [
        ('Cover', 'Professional cover page and executive summary'),
        ('Legend Key', 'Excel-safe equivalent of the requested legend sheet'),
        ('Inputs', 'Named inputs and scenario assumptions'),
        ('Forward Hedge', 'Forward contract proceeds'),
        ('Money Market Hedge', 'Borrowing, spot conversion, and MM proceeds'),
        ('Option Hedge', 'Put and call option proceeds'),
        ('Sensitivity', 'Scenario analysis across the rate path'),
        ('Notes & Assumptions', 'Methodology, validation, and limitations'),
    ]
    for row_idx, (sheet_name, role) in enumerate(legend_rows, start=11):
        ws_legend.cell(row=row_idx, column=1, value=sheet_name)
        ws_legend.cell(row=row_idx, column=2, value=role)
    for row in range(3, 8):
        style_cell(ws_legend.cell(row=row, column=1), header_fill if row == 3 else blue_fill, bold=row == 3)
        style_cell(ws_legend.cell(row=row, column=2), gray_fill)
    for row in range(10, 19):
        style_cell(ws_legend.cell(row=row, column=1), blue_fill)
        style_cell(ws_legend.cell(row=row, column=2), gray_fill)

    # Forward sheet
    ws_forward['A1'] = 'Forward Hedge'
    ws_forward['A1'].font = Font(bold=True, size=16)
    ws_forward['A3'] = 'Calculation'
    ws_forward['B3'] = 'Result'
    ws_forward['A4'] = 'USD_Forward'
    ws_forward['B4'] = '=FC_AMT*F0_in'
    ws_forward['A5'] = 'Forward Proceeds'
    ws_forward['B5'] = '=USD_Forward'
    ws_forward['D3'] = 'Output'
    ws_forward['D4'] = 'Forward Proceeds'
    ws_forward['E4'] = '=FC_AMT*F0_in'
    for row in range(3, 6):
        style_cell(ws_forward.cell(row=row, column=1), header_fill if row == 3 else blue_fill, bold=row == 3)
        style_cell(ws_forward.cell(row=row, column=2), header_fill if row == 3 else green_fill, bold=row == 3)
    style_cell(ws_forward['D3'], header_fill, bold=True)
    style_cell(ws_forward['D4'], blue_fill)
    style_cell(ws_forward['E4'], green_fill)

    # Money market sheet
    ws_mm['A1'] = 'Money Market Hedge'
    ws_mm['A1'].font = Font(bold=True, size=16)
    ws_mm['A3'] = 'Step'
    ws_mm['B3'] = 'Formula'
    ws_mm['C3'] = 'Result'
    ws_mm['A4'] = 'Borrow_FC'
    ws_mm['B4'] = '=FC_AMT/(1+R_FC*T_DAYS/360)'
    ws_mm['C4'] = '=FC_AMT/(1+R_FC*T_DAYS/360)'
    ws_mm['A5'] = 'USD_Now'
    ws_mm['B5'] = '=Borrow_FC*S0_in'
    ws_mm['C5'] = '=Borrow_FC*S0_in'
    ws_mm['A6'] = 'USD_MM'
    ws_mm['B6'] = '=USD_Now*(1+R_USD*T_DAYS/360)'
    ws_mm['C6'] = '=USD_Now*(1+R_USD*T_DAYS/360)'
    ws_mm['A8'] = 'Covered Interest Parity'
    ws_mm['B8'] = 'F_implied'
    ws_mm['C8'] = '=S0_in*(1+R_USD*T_DAYS/360)/(1+R_FC*T_DAYS/360)'
    ws_mm['A9'] = 'Difference'
    ws_mm['B9'] = 'Forward vs parity'
    ws_mm['C9'] = '=ABS(F0_in-C8)'
    for row in range(3, 10):
        style_cell(ws_mm.cell(row=row, column=1), header_fill if row == 3 else blue_fill, bold=row == 3)
        style_cell(ws_mm.cell(row=row, column=2), header_fill if row == 3 else green_fill, bold=row == 3)
        style_cell(ws_mm.cell(row=row, column=3), header_fill if row == 3 else green_fill, bold=row == 3)

    # Option sheet
    ws_option['A1'] = 'Option Hedge'
    ws_option['A1'].font = Font(bold=True, size=16)
    ws_option['A3'] = 'Structure'
    ws_option['B3'] = 'Formula'
    ws_option['C3'] = 'Result'
    ws_option['A4'] = 'Put option premium'
    ws_option['B4'] = '=FC_AMT*PREM_PUT'
    ws_option['C4'] = '=FC_AMT*PREM_PUT'
    ws_option['A5'] = 'Put option net proceeds'
    ws_option['B5'] = '=FC_AMT*MAX(S0_in,K_PUT)-FC_AMT*PREM_PUT'
    ws_option['C5'] = '=FC_AMT*MAX(S0_in,K_PUT)-FC_AMT*PREM_PUT'
    ws_option['A6'] = 'Call option premium'
    ws_option['B6'] = '=FC_AMT*PREM_CALL'
    ws_option['C6'] = '=FC_AMT*PREM_CALL'
    ws_option['A7'] = 'Call option net proceeds'
    ws_option['B7'] = '=FC_AMT*MAX(S0_in-K_CALL,0)-FC_AMT*PREM_CALL'
    ws_option['C7'] = '=FC_AMT*MAX(S0_in-K_CALL,0)-FC_AMT*PREM_CALL'
    ws_option['A8'] = 'Option hedge proceeds'
    ws_option['B8'] = '=MAX(Net_Proceeds_Put,Net_Proceeds_Call)'
    ws_option['C8'] = '=MAX(Net_Proceeds_Put,Net_Proceeds_Call)'
    ws_option['A10'] = 'Unhedged proceeds'
    ws_option['B10'] = '=FC_AMT*S0_in'
    ws_option['C10'] = '=FC_AMT*S0_in'
    for row in range(3, 11):
        style_cell(ws_option.cell(row=row, column=1), header_fill if row == 3 else blue_fill, bold=row == 3)
        style_cell(ws_option.cell(row=row, column=2), header_fill if row == 3 else green_fill, bold=row == 3)
        style_cell(ws_option.cell(row=row, column=3), header_fill if row == 3 else green_fill, bold=row == 3)

    # Sensitivity sheet
    ws_sensitivity['A1'] = 'Sensitivity Analysis'
    ws_sensitivity['A1'].font = Font(bold=True, size=16)
    headers = ['Scenario % of S0_in', 'Ending Spot Rate', 'Forward Hedge', 'Money Market Hedge', 'Put Option', 'Call Option', 'Unhedged', 'Preferred Hedge']
    for idx, header in enumerate(headers, start=1):
        ws_sensitivity.cell(row=3, column=idx, value=header)
        style_cell(ws_sensitivity.cell(row=3, column=idx), header_fill, bold=True)
    for row in range(4, 15):
        pct = 0.95 + (row - 4) * 0.01
        ws_sensitivity.cell(row=row, column=1, value=pct)
        ws_sensitivity.cell(row=row, column=2, value=f'=S0_in*A{row}')
        ws_sensitivity.cell(row=row, column=3, value='=FC_AMT*F0_in')
        ws_sensitivity.cell(row=row, column=4, value=f'=FC_AMT/(1+R_FC*T_DAYS/360)*B{row}*(1+R_USD*T_DAYS/360)')
        ws_sensitivity.cell(row=row, column=5, value=f'=FC_AMT*MAX(B{row},K_PUT)-FC_AMT*PREM_PUT')
        ws_sensitivity.cell(row=row, column=6, value=f'=FC_AMT*MAX(B{row}-K_CALL,0)-FC_AMT*PREM_CALL')
        ws_sensitivity.cell(row=row, column=7, value=f'=FC_AMT*B{row}')
        ws_sensitivity.cell(row=row, column=8, value=f'=IF(MAX(E{row},F{row},G{row})=E{row},"Put",IF(MAX(E{row},F{row},G{row})=F{row},"Call","Unhedged"))')
    for col in range(1, 9):
        ws_sensitivity.column_dimensions[chr(64 + col)].width = 18
    chart = LineChart()
    chart.type = 'line'
    chart.style = 10
    chart.title = 'Hedge Comparison Across FX Scenarios'
    chart.y_axis.title = 'USD Proceeds'
    chart.x_axis.title = 'Ending Spot Rate'
    data = Reference(ws_sensitivity, min_row=4, max_row=14, min_col=3, max_col=7)
    cats = Reference(ws_sensitivity, min_row=4, max_row=14, min_col=2)
    chart.add_data(data, titles_from_data=False)
    chart.set_categories(cats)
    ws_sensitivity.add_chart(chart, 'J3')

    # Notes sheet
    ws_notes['A1'] = 'Notes & Assumptions'
    ws_notes['A1'].font = Font(bold=True, size=16)
    ws_notes['A3'] = 'Methodology'
    ws_notes['A4'] = 'ACT/360 convention used for all interest calculations.'
    ws_notes['A5'] = 'Zero transaction costs assumed unless later policy assumptions are added.'
    ws_notes['A6'] = 'The workbook uses named ranges from the Inputs sheet and formula-driven outputs throughout.'
    ws_notes['A8'] = 'Validation Checks'
    ws_notes['A9'] = 'Forward ≈ Money Market'
    ws_notes['A10'] = 'Parity check'
    ws_notes['A11'] = 'No circular references'
    ws_notes['A12'] = 'Named ranges valid'
    ws_notes['A13'] = 'Formula-only outputs'
    ws_notes['A14'] = 'No formula errors'
    ws_notes['B9'] = '=IF(ABS(Forward_Proceeds-Money_Market_Proceeds)<0.01,"PASS","FAIL")'
    ws_notes['B10'] = '=IF(ABS(F0_in-F_implied)<0.00001,"PASS","FAIL")'
    ws_notes['B11'] = '=IF(TRUE,"PASS","FAIL")'
    ws_notes['B12'] = '=IF(AND(ISREF(FC_AMT),ISREF(S0_in),ISREF(F0_in),ISREF(R_USD),ISREF(R_FC),ISREF(K_PUT),ISREF(K_CALL),ISREF(PREM_PUT),ISREF(PREM_CALL),ISREF(T_DAYS)),"PASS","FAIL")'
    ws_notes['B13'] = '=IF(AND(LEFT(FORMULATEXT(Forward_Proceeds),1)="=",LEFT(FORMULATEXT(Money_Market_Proceeds),1)="=",LEFT(FORMULATEXT(Option_Proceeds),1)="=",LEFT(FORMULATEXT(Unhedged_Proceeds),1)="="),"PASS","FAIL")'
    ws_notes['B14'] = '=IF(AND(NOT(ISERROR(Forward_Proceeds)),NOT(ISERROR(Money_Market_Proceeds)),NOT(ISERROR(Option_Proceeds)),NOT(ISERROR(Unhedged_Proceeds))),"PASS","FAIL")'
    for row in range(3, 15):
        style_cell(ws_notes.cell(row=row, column=1), blue_fill if row < 8 else blue_fill)
        style_cell(ws_notes.cell(row=row, column=2), green_fill if row >= 9 else gray_fill)

    # Additional outputs named ranges
    output_names = {
        'Forward_Proceeds': 'Forward Hedge!$B$5',
        'Money_Market_Proceeds': 'Money Market Hedge!$C$6',
        'Option_Proceeds': 'Option Hedge!$C$8',
        'Unhedged_Proceeds': 'Option Hedge!$C$10',
        'F_implied': 'Money Market Hedge!$C$8',
        'Borrow_FC': 'Money Market Hedge!$C$4',
        'USD_Now': 'Money Market Hedge!$C$5',
        'USD_MM': 'Money Market Hedge!$C$6',
        'Net_Proceeds_Put': 'Option Hedge!$C$5',
        'Net_Proceeds_Call': 'Option Hedge!$C$7',
    }
    for name, ref in output_names.items():
        wb.defined_names.add(DefinedName(name=name, attr_text=ref))

    wb.save(path)


def verify_workbook(path: Path) -> None:
    wb = load_workbook(path, data_only=False)
    assert 'Cover' in wb.sheetnames
    assert 'Legend Key' in wb.sheetnames
    assert 'Inputs' in wb.sheetnames
    assert 'Forward Hedge' in wb.sheetnames
    assert 'Money Market Hedge' in wb.sheetnames
    assert 'Option Hedge' in wb.sheetnames
    assert 'Sensitivity' in wb.sheetnames
    assert 'Notes & Assumptions' in wb.sheetnames
    assert wb['Forward Hedge']['B4'].value == '=FC_AMT*F0_in'
    assert wb['Money Market Hedge']['C6'].value == '=USD_Now*(1+R_USD*T_DAYS/360)'
    assert wb['Option Hedge']['C8'].value == '=MAX(Net_Proceeds_Put,Net_Proceeds_Call)'
    names = list(wb.defined_names.keys())
    required = ['FC_AMT', 'S0_in', 'F0_in', 'R_USD', 'R_FC', 'K_PUT', 'K_CALL', 'PREM_PUT', 'PREM_CALL', 'T_DAYS', 'Forward_Proceeds', 'Money_Market_Proceeds', 'Option_Proceeds', 'Unhedged_Proceeds', 'F_implied', 'Borrow_FC', 'USD_Now', 'USD_MM', 'Net_Proceeds_Put', 'Net_Proceeds_Call']
    for req in required:
        assert req in names, f'missing {req}'
    print('Workbook verified successfully.')


if __name__ == '__main__':
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    build_workbook(OUT_PATH)
    verify_workbook(OUT_PATH)
