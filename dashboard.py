import csv
import os
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from data_loader import load_healthcare_data
from analysis import (
    get_record_count,
    get_age_statistics,
    get_billing_statistics,
    get_length_of_stay_statistics,
    get_frequency,
    get_monthly_admissions,
    compare_billing,
    inspect_data_quality
)


# ==========================================
# APPLICATION CONFIGURATION
# ==========================================

BACKGROUND = "#F3F6FA"
SIDEBAR = "#142238"
WHITE = "#FFFFFF"
ACCENT = "#13A88A"
BLUE = "#3978B8"
TEXT = "#172B4D"
MUTED = "#66788A"
BORDER = "#DFE6EE"

FONT = "Segoe UI"

DATASET_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "healthcare_dataset.csv"
)


# ==========================================
# MAIN DASHBOARD
# ==========================================

class HealthcareDashboard:
    """Interactive dashboard for synthetic healthcare data."""

    def __init__(self, root, records):
        self.root = root
        self.records = records
        self.filtered_records = records.copy()

        self.root.title(
            "HealthScope | Healthcare Dashboard"
        )

        self.root.geometry("1250x750")
        self.root.minsize(950, 600)
        self.root.configure(bg=BACKGROUND)

        self.search_var = tk.StringVar()
        self.condition_var = tk.StringVar(value="All")
        self.admission_var = tk.StringVar(value="All")
        self.result_var = tk.StringVar(value="All")

        self.patient_table = None
        self.result_count_label = None

        self.sidebar = tk.Frame(
            self.root,
            bg=SIDEBAR,
            width=220
        )

        self.main_area = tk.Frame(
            self.root,
            bg=BACKGROUND
        )

        self.search_var.trace_add(
            "write",
            self.apply_filters
        )

        self.build_layout()
        self.show_overview()

    # ======================================
    # SIDEBAR AND APPLICATION LAYOUT
    # ======================================

    def build_layout(self):
        """Create the main application layout."""

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar,
            text="♥  HealthScope",
            font=(FONT, 19, "bold"),
            bg=SIDEBAR,
            fg=WHITE
        ).pack(pady=(35, 40))

        navigation = [
            ("Overview", self.show_overview),
            ("Patients", self.show_patients),
            ("Analytics", self.show_analytics),
            ("Data Quality", self.show_data_quality)
        ]

        for title, command in navigation:
            self.add_sidebar_button(
                title,
                command
            )

        self.main_area.pack(
            side="left",
            fill="both",
            expand=True
        )

        style = ttk.Style()

        style.configure(
            "Treeview",
            font=(FONT, 10),
            rowheight=30
        )

        style.configure(
            "Treeview.Heading",
            font=(FONT, 10, "bold")
        )

        tk.Label(
            self.sidebar,
            text="Healthcare Analytics\nCPS4003 Project",
            font=(FONT, 9),
            bg=SIDEBAR,
            fg="#A9B8CA",
            justify="center"
        ).pack(
            side="bottom",
            pady=25
        )

    def add_sidebar_button(self, title, command):
        """Create a sidebar navigation button."""

        tk.Button(
            self.sidebar,
            text=title,
            command=command,
            font=(FONT, 12),
            bg=SIDEBAR,
            fg=WHITE,
            activebackground="#263D59",
            activeforeground=WHITE,
            relief="flat",
            anchor="w",
            padx=25,
            pady=12,
            cursor="hand2"
        ).pack(
            fill="x",
            padx=12,
            pady=4
        )

    def clear_main_area(self):
        """Remove widgets before changing pages."""

        self.patient_table = None
        self.result_count_label = None

        for widget in self.main_area.winfo_children():
            widget.destroy()

    def add_header(self, title, subtitle):
        """Display a consistent page heading."""

        tk.Label(
            self.main_area,
            text=title,
            font=(FONT, 25, "bold"),
            bg=BACKGROUND,
            fg=TEXT
        ).pack(
            anchor="w",
            padx=35,
            pady=(30, 5)
        )

        tk.Label(
            self.main_area,
            text=subtitle,
            font=(FONT, 11),
            bg=BACKGROUND,
            fg=MUTED
        ).pack(
            anchor="w",
            padx=35
        )

    @staticmethod
    def add_stat_card(parent, title, value):
        """Create a reusable statistical summary card."""

        card = tk.Frame(
            parent,
            bg=WHITE,
            padx=12,
            pady=22,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=7
        )

        tk.Label(
            card,
            text=title,
            font=(FONT, 10),
            bg=WHITE,
            fg=MUTED
        ).pack(anchor="w")

        tk.Label(
            card,
            text=value,
            font=(FONT, 21, "bold"),
            bg=WHITE,
            fg=TEXT
        ).pack(
            anchor="w",
            pady=(12, 0)
        )

    # ======================================
    # RESPONSIVE TEXT
    # ======================================

    @staticmethod
    def add_wrapped_label(
        parent,
        text,
        font_size=10,
        pady: int | tuple[int, int] = 0
    ):
        """Display text that adapts to window width."""

        label = tk.Label(
            parent,
            text=text,
            font=(FONT, font_size),
            bg=BACKGROUND,
            fg=MUTED,
            wraplength=650,
            justify="left",
            anchor="w"
        )

        label.pack(
            fill="x",
            padx=35,
            pady=pady
        )

        def update_wrap(event):
            width = max(
                100,
                event.width - 10
            )

            if int(label.cget("wraplength")) != width:
                label.configure(
                    wraplength=width
                )

        label.bind(
            "<Configure>",
            update_wrap
        )

        return label

    # ======================================
    # SCROLLABLE CONTAINER
    # ======================================

    @staticmethod
    def create_scrollable_container(
        parent,
        background=BACKGROUND,
        padding=0
    ):
        """Create a reusable vertically scrollable area."""

        canvas = tk.Canvas(
            parent,
            bg=background,
            highlightthickness=0
        )

        scrollbar = ttk.Scrollbar(
            parent,
            orient="vertical",
            command=canvas.yview
        )

        content = tk.Frame(
            canvas,
            bg=background,
            padx=padding,
            pady=padding
        )

        window_id = canvas.create_window(
            (0, 0),
            window=content,
            anchor="nw"
        )

        def update_scroll_region(_event):
            canvas.configure(
                scrollregion=canvas.bbox("all")
            )

        def resize_content(event):
            canvas.itemconfigure(
                window_id,
                width=event.width
            )

        content.bind(
            "<Configure>",
            update_scroll_region
        )

        canvas.bind(
            "<Configure>",
            resize_content
        )

        canvas.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        return content

    # ======================================
    # TABLE SCROLLBARS
    # ======================================

    @staticmethod
    def add_table_scrollbars(parent, table):
        """Attach horizontal and vertical scrollbars."""

        vertical = ttk.Scrollbar(
            parent,
            orient="vertical",
            command=table.yview
        )

        horizontal = ttk.Scrollbar(
            parent,
            orient="horizontal",
            command=table.xview
        )

        table.configure(
            yscrollcommand=vertical.set,
            xscrollcommand=horizontal.set
        )

        parent.grid_rowconfigure(
            0,
            weight=1
        )

        parent.grid_columnconfigure(
            0,
            weight=1
        )

        table.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        vertical.grid(
            row=0,
            column=1,
            sticky="ns"
        )

        horizontal.grid(
            row=1,
            column=0,
            sticky="ew"
        )

    # ======================================
    # REUSABLE TABLE CREATION
    # ======================================

    def create_table(
        self,
        parent,
        columns,
        widths,
        centred_columns=()
    ):
        """Create a consistently styled scrollable table."""

        table = ttk.Treeview(
            parent,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        for column, width in zip(columns, widths):
            table.heading(
                column,
                text=column
            )

            table.column(
                column,
                width=width,
                minwidth=50,
                stretch=False,
                anchor=(
                    "center"
                    if column in centred_columns
                    else "w"
                )
            )

        table.tag_configure(
            "even",
            background=WHITE
        )

        table.tag_configure(
            "odd",
            background="#F0F5F9"
        )

        self.add_table_scrollbars(
            parent,
            table
        )

        return table

    # ======================================
    # OVERVIEW PAGE
    # ======================================

    def show_overview(self):
        """Display the principal healthcare statistics."""

        self.clear_main_area()

        self.add_header(
            "Healthcare Overview",
            "Summary of the healthcare dataset"
        )

        ages = get_age_statistics(
            self.records
        )

        billing = get_billing_statistics(
            self.records
        )

        stays = get_length_of_stay_statistics(
            self.records
        )

        average_age = (
            f"{float(ages['average']):.1f} years"
            if ages and ages.get("average") is not None
            else "N/A"
        )

        average_stay = (
            f"{float(stays['average']):.1f} days"
            if stays and stays.get("average") is not None
            else "N/A"
        )

        total_billing = (
            f"£{float(billing['total']) / 1000000:.2f}m"
            if billing and billing.get("total") is not None
            else "N/A"
        )

        row = tk.Frame(
            self.main_area,
            bg=BACKGROUND
        )

        row.pack(
            fill="x",
            padx=28,
            pady=(35, 20)
        )

        statistics = [
            (
                "Total Records",
                str(get_record_count(self.records))
            ),
            ("Average Age", average_age),
            ("Average Stay", average_stay),
            ("Total Billing", total_billing)
        ]

        for title, value in statistics:
            self.add_stat_card(
                row,
                title,
                value
            )

        self.add_wrapped_label(
            self.main_area,
            (
                "Select Patients to explore records, "
                "Analytics to view trends, or Data Quality "
                "to investigate unusual records."
            ),
            font_size=12,
            pady=25
        )

        self.add_wrapped_label(
            self.main_area,
            (
                "This application uses synthetic healthcare "
                "data for educational analysis. Its findings "
                "must not be used for clinical decisions."
            ),
            font_size=10,
            pady=10
        )

    # ======================================
    # PATIENT FILTERS
    # ======================================

    def apply_filters(self, *_args):
        """Apply combined patient and doctor search filters."""

        search = (
            self.search_var.get()
            .strip()
            .casefold()
        )

        condition = self.condition_var.get()
        admission = self.admission_var.get()
        result = self.result_var.get()

        filtered = []

        for record in self.records:
            name = str(
                record["Name"]
            ).casefold()

            doctor = str(
                record["Doctor"]
            ).casefold()

            matches_search = (
                search in name
                or search in doctor
            )

            matches_condition = (
                condition == "All"
                or record["Medical Condition"] == condition
            )

            matches_admission = (
                admission == "All"
                or record["Admission Type"] == admission
            )

            matches_result = (
                result == "All"
                or record["Test Results"] == result
            )

            if (
                matches_search
                and matches_condition
                and matches_admission
                and matches_result
            ):
                filtered.append(record)

        self.filtered_records = filtered

        self.update_patient_table()

    def reset_filters(self):
        """Restore all patient records."""

        self.condition_var.set("All")
        self.admission_var.set("All")
        self.result_var.set("All")
        self.search_var.set("")

    # ======================================
    # PATIENT EXPLORER
    # ======================================

    def show_patients(self):
        """Display searchable and filterable patient records."""

        self.clear_main_area()

        self.add_header(
            "Patient Explorer",
            "Search patients and view healthcare records"
        )

        filters = tk.Frame(
            self.main_area,
            bg=WHITE,
            padx=15,
            pady=15,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        filters.pack(
            fill="x",
            padx=35,
            pady=(25, 15)
        )

        tk.Label(
            filters,
            text="Patient / Doctor",
            bg=WHITE,
            fg=TEXT
        ).grid(
            row=0,
            column=0,
            sticky="w"
        )

        ttk.Entry(
            filters,
            textvariable=self.search_var,
            width=18
        ).grid(
            row=1,
            column=0,
            padx=(0, 10),
            pady=(8, 0),
            sticky="ew"
        )

        filter_options = [
            (
                "Medical Condition",
                self.condition_var,
                "Medical Condition",
                15
            ),
            (
                "Admission Type",
                self.admission_var,
                "Admission Type",
                12
            ),
            (
                "Test Result",
                self.result_var,
                "Test Results",
                12
            )
        ]

        for column, option in enumerate(
            filter_options,
            start=1
        ):
            (
                heading,
                filter_variable,
                filter_field,
                width
            ) = option

            choices = sorted({
                str(record[filter_field])
                for record in self.records
            })

            tk.Label(
                filters,
                text=heading,
                bg=WHITE,
                fg=TEXT
            ).grid(
                row=0,
                column=column,
                sticky="w"
            )

            dropdown = ttk.Combobox(
                filters,
                textvariable=filter_variable,
                values=["All"] + choices,
                state="readonly",
                width=width
            )

            dropdown.grid(
                row=1,
                column=column,
                padx=(0, 10),
                pady=(8, 0),
                sticky="ew"
            )

            dropdown.bind(
                "<<ComboboxSelected>>",
                self.apply_filters
            )

        for column in range(4):
            filters.grid_columnconfigure(
                column,
                weight=1
            )

        button_frame = tk.Frame(
            filters,
            bg=WHITE
        )

        button_frame.grid(
            row=2,
            column=0,
            columnspan=4,
            sticky="e",
            pady=(12, 0)
        )

        buttons = [
            (
                "Reset",
                self.reset_filters,
                ACCENT
            ),
            (
                "Export CSV",
                self.export_filtered_records,
                BLUE
            )
        ]

        for title, command, colour in buttons:
            tk.Button(
                button_frame,
                text=title,
                command=command,
                bg=colour,
                fg=WHITE,
                relief="flat",
                padx=12,
                pady=6,
                cursor="hand2"
            ).pack(
                side="left",
                padx=(10, 0)
            )

        self.result_count_label = tk.Label(
            self.main_area,
            bg=BACKGROUND,
            fg=MUTED,
            font=(FONT, 11)
        )

        self.result_count_label.pack(
            anchor="w",
            padx=35,
            pady=(0, 10)
        )

        table_frame = tk.Frame(
            self.main_area,
            bg=BACKGROUND
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=(0, 25)
        )

        columns = (
            "No.",
            "Name",
            "Age",
            "Gender",
            "Medical Condition",
            "Doctor",
            "Hospital",
            "Admission Type",
            "Test Results"
        )

        widths = (
            55,
            160,
            65,
            85,
            145,
            170,
            170,
            130,
            120
        )

        self.patient_table = self.create_table(
            table_frame,
            columns,
            widths,
            centred_columns=("No.", "Age")
        )

        self.patient_table.bind(
            "<Double-1>",
            self.show_patient_details
        )

        self.apply_filters()

    # ======================================
    # UPDATE PATIENT TABLE
    # ======================================

    def update_patient_table(self):
        """Refresh the patient table after filtering."""

        if self.patient_table is None:
            return

        items = self.patient_table.get_children()

        if items:
            self.patient_table.delete(*items)

        for index, record in enumerate(
            self.filtered_records
        ):
            self.patient_table.insert(
                "",
                "end",
                iid=str(index),
                values=(
                    index + 1,
                    str(record["Name"]).title(),
                    record["Age"],
                    record["Gender"],
                    record["Medical Condition"],
                    record["Doctor"],
                    record["Hospital"],
                    record["Admission Type"],
                    record["Test Results"]
                ),
                tags=(
                    "even"
                    if index % 2 == 0
                    else "odd",
                )
            )

        if self.result_count_label is not None:
            self.result_count_label.config(
                text=(
                    f"Showing {len(self.filtered_records)} "
                    f"of {len(self.records)} records"
                )
            )

    # ======================================
    # PATIENT DETAILS
    # ======================================

    def show_patient_details(self, _event=None):
        """Open the selected patient's complete record."""

        if self.patient_table is None:
            return

        selection = self.patient_table.selection()

        if not selection:
            return

        index = int(selection[0])

        if 0 <= index < len(self.filtered_records):
            self.open_record_details(
                self.filtered_records[index]
            )

    def open_record_details(self, record):
        """Display all fields of an individual record."""

        window = tk.Toplevel(self.root)

        window.title(
            "Patient Record Details"
        )

        window.geometry("600x650")
        window.minsize(480, 400)
        window.configure(bg=BACKGROUND)

        tk.Label(
            window,
            text="Patient Record Details",
            font=(FONT, 20, "bold"),
            bg=BACKGROUND,
            fg=TEXT
        ).pack(
            anchor="w",
            padx=25,
            pady=(20, 15)
        )

        container = tk.Frame(
            window,
            bg=BACKGROUND
        )

        container.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(0, 20)
        )

        details = self.create_scrollable_container(
            container,
            background=WHITE,
            padding=15
        )

        for field_name, value in record.items():
            if field_name == "Name":
                display_value = str(value).title()

            elif field_name == "Billing Amount":
                display_value = (
                    f"£{float(value):,.2f}"
                )

            elif field_name in (
                "Date of Admission",
                "Discharge Date"
            ):
                display_value = value.strftime(
                    "%d/%m/%Y"
                )

            else:
                display_value = str(value)

            row = tk.Frame(
                details,
                bg=WHITE
            )

            row.pack(
                fill="x",
                pady=7
            )

            tk.Label(
                row,
                text=f"{field_name}:",
                font=(FONT, 10, "bold"),
                bg=WHITE,
                fg=TEXT,
                width=19,
                anchor="w"
            ).pack(side="left")

            value_label = tk.Label(
                row,
                text=display_value,
                font=(FONT, 10),
                bg=WHITE,
                fg=MUTED,
                anchor="w",
                wraplength=290,
                justify="left"
            )

            value_label.pack(
                side="left",
                fill="x",
                expand=True
            )

            value_label.bind(
                "<Configure>",
                self.resize_detail_label
            )

    @staticmethod
    def resize_detail_label(event):
        """Keep patient details readable when resized."""

        width = max(
            60,
            event.width - 8
        )

        if int(event.widget.cget("wraplength")) != width:
            event.widget.configure(
                wraplength=width
            )

    # ======================================
    # SAFE CSV EXPORT
    # ======================================

    @staticmethod
    def safe_csv_value(cell_value):
        """
        Reduce spreadsheet formula injection risks
        while preserving numerical values.
        """

        if isinstance(cell_value, (int, float)):
            return cell_value

        cell_text = str(cell_value)

        if (
            cell_text.startswith(
                ("\t", "\r", "\n")
            )
            or cell_text.lstrip().startswith(
                ("=", "+", "-", "@")
            )
        ):
            return "'" + cell_text

        return cell_text

    @staticmethod
    def is_protected_dataset(filename):
        """Check whether a destination refers to the dataset."""

        source_path = os.path.normcase(
            os.path.realpath(DATASET_PATH)
        )

        export_path = os.path.normcase(
            os.path.realpath(filename)
        )

        if source_path == export_path:
            return True

        if (
            os.path.exists(filename)
            and os.path.exists(DATASET_PATH)
        ):
            return os.path.samefile(
                filename,
                DATASET_PATH
            )

        return False

    def export_filtered_records(self):
        """Export the currently filtered patient records."""

        if not self.filtered_records:
            messagebox.showwarning(
                "No Records",
                "There are no records to export.",
                parent=self.root
            )

            return

        filename = filedialog.asksaveasfilename(
            title="Export Filtered Patient Records",
            defaultextension=".csv",
            filetypes=[
                ("CSV Files", "*.csv")
            ],
            initialfile="healthscope_export.csv",
            parent=self.root
        )

        if not filename:
            return

        try:
            if self.is_protected_dataset(filename):
                messagebox.showwarning(
                    "Protected Dataset",
                    (
                        "The original healthcare dataset "
                        "cannot be overwritten.\n\n"
                        "Please select a different filename."
                    ),
                    parent=self.root
                )

                return

            if not filename.lower().endswith(".csv"):
                messagebox.showwarning(
                    "Invalid File Type",
                    "Please select a CSV filename.",
                    parent=self.root
                )

                return

            with open(
                filename,
                "w",
                newline="",
                encoding="utf-8-sig"
            ) as file:

                writer = csv.writer(file)

                columns = list(
                    self.filtered_records[0].keys()
                )

                writer.writerow(
                    ["No."] + columns
                )

                for index, record in enumerate(
                    self.filtered_records,
                    start=1
                ):
                    values = []

                    for column in columns:
                        value = record[column]

                        if column == "Name":
                            value = str(value).title()

                        elif column in (
                            "Date of Admission",
                            "Discharge Date"
                        ):
                            value = value.strftime(
                                "%d/%m/%Y"
                            )

                        elif column == "Billing Amount":
                            values.append(
                                f"{float(value):.2f}"
                            )

                            continue

                        values.append(
                            self.safe_csv_value(value)
                        )

                    writer.writerow(
                        [index] + values
                    )

            messagebox.showinfo(
                "Export Successful",
                (
                    f"Successfully exported "
                    f"{len(self.filtered_records)} records."
                ),
                parent=self.root
            )

        except (OSError, csv.Error) as error:
            messagebox.showerror(
                "Export Failed",
                str(error),
                parent=self.root
            )

    # ======================================
    # INTERACTIVE ANALYTICS PAGE
    # ======================================

    def show_analytics(self):
        """Display interactive healthcare analytics."""

        self.clear_main_area()

        self.add_header(
            "Healthcare Analytics",
            "Explore medical conditions, admissions "
            "and billing trends"
        )

        filters = tk.Frame(
            self.main_area,
            bg=WHITE,
            padx=15,
            pady=15,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        filters.pack(
            fill="x",
            padx=35,
            pady=(20, 10)
        )

        fields = (
            "Medical Condition",
            "Admission Type",
            "Test Results"
        )

        variables = [
            tk.StringVar(value="All")
            for _ in fields
        ]

        dropdowns = []

        for column, (
            filter_field,
            filter_variable
        ) in enumerate(
            zip(fields, variables)
        ):
            choices = sorted({
                str(record[filter_field])
                for record in self.records
            })

            tk.Label(
                filters,
                text=filter_field,
                bg=WHITE,
                fg=TEXT,
                font=(FONT, 10)
            ).grid(
                row=0,
                column=column,
                sticky="w"
            )

            dropdown = ttk.Combobox(
                filters,
                textvariable=filter_variable,
                values=["All"] + choices,
                state="readonly",
                width=15
            )

            dropdown.grid(
                row=1,
                column=column,
                sticky="ew",
                padx=(0, 12),
                pady=(8, 0)
            )

            filters.grid_columnconfigure(
                column,
                weight=1
            )

            dropdowns.append(dropdown)

        count_label = tk.Label(
            self.main_area,
            bg=BACKGROUND,
            fg=MUTED,
            font=(FONT, 11, "bold")
        )

        count_label.pack(
            anchor="w",
            padx=35,
            pady=(5, 5)
        )

        container = tk.Frame(
            self.main_area,
            bg=BACKGROUND
        )

        container.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(0, 20)
        )

        content = self.create_scrollable_container(
            container,
            background=BACKGROUND
        )

        def refresh(_event=None):
            """Refresh charts using the selected filters."""

            selected_values = [
                selected_variable.get()
                for selected_variable in variables
            ]

            matching_records = [
                record
                for record in self.records
                if all(
                    selected_value == "All"
                    or record[record_field] == selected_value
                    for record_field, selected_value in zip(
                        fields,
                        selected_values
                    )
                )
            ]

            count_label.config(
                text=(
                    f"Showing {len(matching_records)} "
                    f"of {len(self.records)} records"
                )
            )

            for widget in content.winfo_children():
                widget.destroy()

            if not matching_records:
                tk.Label(
                    content,
                    text="No records match these filters.",
                    bg=BACKGROUND,
                    fg=TEXT,
                    font=(FONT, 12)
                ).pack(pady=30)

                return

            self.render_analytics(
                content,
                matching_records
            )

        def reset():
            """Restore the complete analytics dataset."""

            for reset_variable in variables:
                reset_variable.set("All")

            refresh()

        tk.Button(
            filters,
            text="Reset",
            command=reset,
            bg=ACCENT,
            fg=WHITE,
            relief="flat",
            padx=15,
            pady=4,
            cursor="hand2"
        ).grid(
            row=1,
            column=3,
            padx=5
        )

        for filter_dropdown in dropdowns:
            filter_dropdown.bind(
                "<<ComboboxSelected>>",
                refresh
            )

        refresh()

    # ======================================
    # RENDER ANALYTICS CHARTS
    # ======================================

    def render_analytics(self, content, records):
        """Draw charts for the selected record subset."""

        # ==================================
        # CHART 1: MEDICAL CONDITIONS
        # ==================================

        conditions = get_frequency(
            records,
            "Medical Condition"
        )

        fig1 = Figure(
            figsize=(9, 4),
            dpi=100
        )

        ax1 = fig1.add_subplot(111)

        ax1.bar(
            list(conditions.keys()),
            list(conditions.values()),
            color=ACCENT
        )

        ax1.set_title(
            "Patients by Medical Condition"
        )

        ax1.set_ylabel(
            "Number of Records"
        )

        ax1.tick_params(
            axis="x",
            rotation=25
        )

        ax1.grid(
            axis="y",
            alpha=0.15
        )

        fig1.tight_layout()

        self.add_chart(
            content,
            fig1
        )

        # ==================================
        # CHART 2: ADMISSION TYPES
        # ==================================

        admissions = get_frequency(
            records,
            "Admission Type"
        )

        fig2 = Figure(
            figsize=(9, 4),
            dpi=100
        )

        ax2 = fig2.add_subplot(111)

        if admissions:
            ax2.pie(
                list(admissions.values()),
                labels=list(admissions.keys()),
                autopct="%1.1f%%",
                colors=[
                    ACCENT,
                    BLUE,
                    "#E5A84B"
                ]
            )

        else:
            ax2.text(
                0.5,
                0.5,
                "No admission data available",
                ha="center",
                va="center"
            )

        ax2.set_title(
            "Admission Type Distribution"
        )

        fig2.tight_layout()

        self.add_chart(
            content,
            fig2
        )

        # ==================================
        # CHART 3: MONTHLY ADMISSION TRENDS
        # ==================================

        monthly = get_monthly_admissions(
            records
        )

        fig3 = Figure(
            figsize=(9, 4),
            dpi=100
        )

        ax3 = fig3.add_subplot(111)

        full_monthly_data = get_monthly_admissions(
            self.records
        )

        # Explicit string conversion prevents
        # ambiguous static type inference.

        all_months: list[str] = sorted(
            str(month_key)
            for month_key in full_monthly_data.keys()
        )

        months: list[str] = []

        if all_months:
            first_month: str = all_months[0]
            last_month: str = all_months[-1]

            year_text, month_text = first_month.split("-")

            year: int = int(year_text)
            month: int = int(month_text)

            current_month: str = (
                f"{year:04d}-{month:02d}"
            )

            # Preserve the full calendar range,
            # including months with zero admissions.

            while current_month <= last_month:
                months.append(current_month)

                month += 1

                if month == 13:
                    year += 1
                    month = 1

                current_month = (
                    f"{year:04d}-{month:02d}"
                )

        counts = [
            monthly.get(month_key, 0)
            for month_key in months
        ]

        ax3.plot(
            list(range(len(months))),
            counts,
            color=BLUE,
            linewidth=2
        )

        ax3.set_title(
            "Monthly Admission Trends"
        )

        ax3.set_ylabel(
            "Number of Admissions"
        )

        ax3.set_xlabel("Month")

        tick_interval = max(
            1,
            len(months) // 10
        )

        positions = list(
            range(
                0,
                len(months),
                tick_interval
            )
        )

        ax3.set_xticks(positions)

        ax3.set_xticklabels(
            [
                months[position]
                for position in positions
            ],
            rotation=35,
            ha="right"
        )

        ax3.grid(alpha=0.2)

        fig3.tight_layout()

        self.add_chart(
            content,
            fig3
        )

        # ==================================
        # CHART 4: AVERAGE BILLING
        # ==================================

        billing = compare_billing(
            records,
            "Medical Condition"
        )

        names = list(billing.keys())

        averages = [
            float(
                billing[condition_name]["average"]
            )
            for condition_name in names
        ]

        fig4 = Figure(
            figsize=(9, 4),
            dpi=100
        )

        ax4 = fig4.add_subplot(111)

        ax4.barh(
            names,
            averages,
            color=BLUE
        )

        ax4.set_title(
            "Average Billing by Medical Condition"
        )

        ax4.set_xlabel(
            "Average Billing (£)"
        )

        ax4.grid(
            axis="x",
            alpha=0.15
        )

        fig4.tight_layout()

        self.add_chart(
            content,
            fig4
        )

    # ======================================
    # DATA QUALITY PAGE
    # ======================================

    def show_data_quality(self):
        """Display data quality warnings and billing outliers."""

        self.clear_main_area()

        self.add_header(
            "Data Quality & Outliers",
            (
                "Review potentially unusual records "
                "in the synthetic dataset"
            )
        )

        counts, findings, low, high = (
            inspect_data_quality(self.records)
        )

        cards = tk.Frame(
            self.main_area,
            bg=BACKGROUND
        )

        cards.pack(
            fill="x",
            padx=28,
            pady=(25, 15)
        )

        for heading, count in counts.items():
            self.add_stat_card(
                cards,
                heading,
                str(count)
            )

        if low is not None and high is not None:
            threshold = (
                "Billing outliers use the 1.5 × IQR rule "
                f"(lower £{float(low):,.2f}; "
                f"upper £{float(high):,.2f}).\n"
                "Negative bills are flagged separately. "
                "Outliers are review flags, "
                "not confirmed errors."
            )

        else:
            threshold = (
                "No non-negative billing amounts "
                "are available for outlier analysis."
            )

        self.add_wrapped_label(
            self.main_area,
            threshold,
            font_size=10,
            pady=(0, 12)
        )

        tk.Label(
            self.main_area,
            text=(
                f"{len(findings)} issue(s) found "
                f"across {len(self.records)} records"
            ),
            font=(FONT, 11, "bold"),
            bg=BACKGROUND,
            fg=TEXT
        ).pack(
            anchor="w",
            padx=35,
            pady=(0, 10)
        )

        frame = tk.Frame(
            self.main_area,
            bg=BACKGROUND
        )

        frame.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=(0, 25)
        )

        columns = (
            "Record No.",
            "Patient",
            "Issue",
            "Billing (£)",
            "Stay (days)"
        )

        widths = (
            100,
            210,
            200,
            150,
            120
        )

        table = self.create_table(
            frame,
            columns,
            widths
        )

        for index, finding in enumerate(findings):
            (
                record_number,
                patient_record,
                issue
            ) = finding

            days = (
                patient_record["Discharge Date"]
                - patient_record["Date of Admission"]
            ).days

            billing_amount = float(
                patient_record["Billing Amount"]
            )

            table.insert(
                "",
                "end",
                iid=str(index),
                values=(
                    record_number,
                    str(patient_record["Name"]).title(),
                    issue,
                    f"{billing_amount:,.2f}",
                    days
                ),
                tags=(
                    "even"
                    if index % 2 == 0
                    else "odd",
                )
            )

        def open_finding(_event=None):
            """Open a flagged healthcare record."""

            selected = table.selection()

            if not selected:
                return

            finding_index = int(selected[0])

            if 0 <= finding_index < len(findings):
                selected_record = findings[
                    finding_index
                ][1]

                self.open_record_details(
                    selected_record
                )

        table.bind(
            "<Double-1>",
            open_finding
        )

    # ======================================
    # INTERACTIVE MATPLOTLIB CHARTS
    # ======================================

    @staticmethod
    def add_chart(parent, figure):
        """Embed a chart with controlled navigation."""

        card = tk.Frame(
            parent,
            bg=WHITE,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        card.pack(
            fill="x",
            padx=5,
            pady=12
        )

        chart = FigureCanvasTkAgg(
            figure,
            master=card
        )

        chart.draw()

        original_limits = [
            (
                axis,
                axis.get_xlim(),
                axis.get_ylim()
            )
            for axis in figure.axes
        ]

        zoom_level = 0
        maximum_zoom = 5

        controls = tk.Frame(
            card,
            bg=WHITE
        )

        controls.pack(
            side="bottom",
            fill="x",
            padx=12,
            pady=12
        )

        status_label = tk.Label(
            controls,
            text="Zoom: 100%",
            font=(FONT, 10),
            bg=WHITE,
            fg=MUTED
        )

        status_label.pack(
            side="right",
            padx=10
        )

        def update_view():
            """Apply a bounded zoom level."""

            factor = 0.8 ** zoom_level

            for axis, x_limits, y_limits in original_limits:

                x_min, x_max = x_limits
                y_min, y_max = y_limits

                x_centre = (x_min + x_max) / 2
                y_centre = (y_min + y_max) / 2

                x_half = (
                    (x_max - x_min) * factor / 2
                )

                y_half = (
                    (y_max - y_min) * factor / 2
                )

                axis.set_xlim(
                    x_centre - x_half,
                    x_centre + x_half
                )

                axis.set_ylim(
                    y_centre - y_half,
                    y_centre + y_half
                )

            percentage = round(100 / factor)

            status_label.configure(
                text=f"Zoom: {percentage}%"
            )

            zoom_in_button.configure(
                state=(
                    "disabled"
                    if zoom_level >= maximum_zoom
                    else "normal"
                )
            )

            zoom_out_button.configure(
                state=(
                    "disabled"
                    if zoom_level == 0
                    else "normal"
                )
            )

            chart.draw_idle()

        def zoom_in():
            """Increase chart magnification."""

            nonlocal zoom_level

            if zoom_level < maximum_zoom:
                zoom_level += 1
                update_view()

        def zoom_out():
            """Reduce chart magnification."""

            nonlocal zoom_level

            if zoom_level > 0:
                zoom_level -= 1
                update_view()

        def reset_view():
            """Restore the original chart view."""

            nonlocal zoom_level

            zoom_level = 0
            update_view()

        def save_chart():
            """Save the current chart as a PNG image."""

            filename = filedialog.asksaveasfilename(
                title="Save Healthcare Chart",
                defaultextension=".png",
                filetypes=[
                    ("PNG Image", "*.png")
                ],
                initialfile="healthscope_chart.png",
                parent=card.winfo_toplevel()
            )

            if not filename:
                return

            try:
                if HealthcareDashboard.is_protected_dataset(
                    filename
                ):
                    messagebox.showwarning(
                        "Protected Dataset",
                        "The original dataset cannot be overwritten.",
                        parent=card.winfo_toplevel()
                    )
                    return

                if not filename.lower().endswith(".png"):
                    messagebox.showwarning(
                        "Invalid File Type",
                        "Please select a PNG filename.",
                        parent=card.winfo_toplevel()
                    )
                    return

                figure.savefig(
                    filename,
                    format="png",
                    dpi=150,
                    bbox_inches="tight"
                )

                messagebox.showinfo(
                    "Chart Saved",
                    "The chart was successfully saved.",
                    parent=card.winfo_toplevel()
                )

            except (OSError, ValueError) as error:
                messagebox.showerror(
                    "Save Failed",
                    str(error),
                    parent=card.winfo_toplevel()
                )

        def create_button(title, command, colour):
            """Create a consistently styled chart button."""

            button = tk.Button(
                controls,
                text=title,
                command=command,
                font=(FONT, 10),
                bg=colour,
                fg=WHITE,
                activebackground=colour,
                activeforeground=WHITE,
                disabledforeground="#C5CED8",
                relief="flat",
                padx=12,
                pady=7,
                cursor="hand2"
            )

            button.pack(
                side="left",
                padx=(0, 8)
            )

            return button

        zoom_in_button = create_button(
            "Zoom In",
            zoom_in,
            BLUE
        )

        zoom_out_button = create_button(
            "Zoom Out",
            zoom_out,
            BLUE
        )

        create_button(
            "Reset View",
            reset_view,
            ACCENT
        )

        create_button(
            "Save Chart",
            save_chart,
            SIDEBAR
        )

        chart.get_tk_widget().pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        update_view()



# ==========================================
# START APPLICATION
# ==========================================

def main():
    """Load the dataset and start the dashboard."""

    root = tk.Tk()

    root.withdraw()

    try:
        records = load_healthcare_data(
            DATASET_PATH
        )

    except (OSError, ValueError, csv.Error) as error:
        messagebox.showerror(
            "Dataset Error",
            (
                "Unable to load the dataset:\n"
                f"{error}"
            ),
            parent=root
        )

        root.destroy()

        return

    if not records:
        messagebox.showerror(
            "Dataset Error",
            "No valid healthcare records were loaded.",
            parent=root
        )

        root.destroy()

        return

    HealthcareDashboard(
        root,
        records
    )

    root.deiconify()

    root.mainloop()


if __name__ == "__main__":
    main()