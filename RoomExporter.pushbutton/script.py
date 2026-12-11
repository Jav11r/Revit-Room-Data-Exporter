
# Revit Room Data Exporter
# Developed for BIM workflow automation

import csv
from pyrevit import revit, DB, forms

doc = revit.doc

rooms = (
    DB.FilteredElementCollector(doc)
    .OfCategory(DB.BuiltInCategory.OST_Rooms)
    .WhereElementIsNotElementType()
    .ToElements()
)

if not rooms:
    forms.alert("No rooms found in this model.")

else:
    path = forms.save_file(
        file_ext="csv",
        default_name="Revit_Rooms"
    )

    if path:
        with open(path, "wb") as f:
            writer = csv.writer(f)

            writer.writerow([
                "Number", "Name", "Level", "Area (m2)"
            ])

            for room in rooms:
                if room.Area <= 0:
                    continue

                number = room.Number
                name = room.Name
                level = doc.GetElement(room.LevelId).Name

                area = DB.UnitUtils.ConvertFromInternalUnits(
                    room.Area,
                    DB.UnitTypeId.SquareMeters
                )

                writer.writerow([
                    number, name, level, round(area, 2)
                ])

        forms.alert("Export completed successfully!")
