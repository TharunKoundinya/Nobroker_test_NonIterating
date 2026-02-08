from openpyxl import load_workbook


class ExcelUtils:
    @staticmethod
    def get_customer_data(path, sheet_name):

        wb = load_workbook(path)
        sheet = wb[sheet_name]

        data = []
        rows = sheet.max_row

        for i in range(2, rows + 1):

            city = sheet.cell(row=i, column=1).value

            localities = [
                sheet.cell(row=i, column=2).value,
                sheet.cell(row=i, column=3).value,
                sheet.cell(row=i, column=4).value
            ]

            # convert 2BHK -> 2
            bhk_raw = str(sheet.cell(row=i, column=5).value)
            bhk_number = ''.join(filter(str.isdigit, bhk_raw))

            min_price = sheet.cell(row=i, column=6).value
            max_price = sheet.cell(row=i, column=7).value
            furnishing = sheet.cell(row=i, column=8).value
            parking = sheet.cell(row=i, column=9).value
            property_type = sheet.cell(row=i, column=10).value

            data.append([
                city,
                localities,
                bhk_number,
                min_price,
                max_price,
                furnishing,
                parking,
                property_type
            ])

        return data
