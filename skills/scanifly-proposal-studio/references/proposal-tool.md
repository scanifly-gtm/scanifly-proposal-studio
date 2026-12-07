# Proposal Tool map

> Field notes from building and testing templates in the Scanifly Proposal Tool. Menu labels, limits, and renderer behavior can differ by account and release. When something here doesn't match what you see, trust the screen and tell the user.

Sidebar groups, labels, permissions, and available features can vary by deployment and account. Expand the sidebar or its group to reveal child entries. Use the portal hostname to confirm the environment. The Proposal Tool is embedded in an iframe inside the Scanifly portal.

## Proposal workflow

| Menu | What it controls |
| --- | --- |
| Dashboard | Recent proposals, counts and values by status, and the New Proposal entry point. |
| Analytics | Conversion funnel and value by status. Filter by date window and date basis. Group by module, financing, utility, or installation type. |
| New Proposal | Search for a project, then choose a design. Opening the wizard can clear the working preview. Use **Saved Proposals → Open** to return to an existing saved draft. |
| Editor | Design import and sync, image selection, utility source and consumption, Simple Design when enabled, financing, equipment, installation type, incentives, adders, input variables, and cost breakdown. **Generate Proposal** saves the edited inputs and opens the preview. |
| Active Proposal → Standard Proposal | Built-in pages and page toggles, saved defaults, Present, PDF printing, and Save PDF to Portal. |
| Active Proposal → Custom | Select a template and view it with live proposal data. Inspect its missing-variable warning and the assembled pages. Present, Print / Save PDF, and Save PDF to Portal are separate actions. |
| Active Proposal → Reports | Technical and financial detail, assumptions, financing comparisons, and yearly cash-flow tables. Expand **All Years** and check which option each table represents. |
| Active Proposal → Data Export | Create a CSV/JSON export template, select variables, and reorder fields. A manual template can start with customer fields selected. Clear the selection first when the requested export contains only technical metrics. AI generation depends on configured credentials. |
| Saved Proposals → Saved Proposals | Search, sort, filter by status, and Open. The row menu includes Preview, Duplicate, Rename, SignNow, and Delete. A copy is useful for testing changes on an existing design. Loading a saved proposal can also change the active preset. |
| Saved Proposals → Compare Proposals | Select two saved proposals and compare them. This compares separate saved proposals. The Reports financing comparison compares financing options within one proposal. |
| Back to Scanifly | Return to the portal. |

In Editor, usage comes in from the Scanifly project automatically, with **Simple** (annual) and **Advanced** (monthly) modes. **Use Preset** selects a utility from the preset library. **Use Manual** lets the proposal override the rate, inflation, and monthly service fee. The usage section can use an annual amount or detailed monthly values. Finance options support cash, loan, and lease/PPA. The first option is the main case. Read the displayed assumptions and determine which draft is open before using Generate Proposal.

## Build or update

1. For a new proposal, open **New Proposal**, choose the project and design, and confirm imported system size, production, consumption, and selected images. Choose the preset before entering overrides. Scanifly documents that the last preset used for a design becomes the default the next time that design is used, so verify it even for a familiar project. For an update, use **Saved Proposals → Open** and confirm the breadcrumb and assigned preset. The row menu's **Duplicate** opens a name prompt for a separate saved scenario. Verify the new row before doing any work on the copy. If the browser closes after submitting the duplicate, search for the named copy before retrying. See [Scanifly's preset guide](https://help.scanifly.com/presets-how-settings-are-grouped-and-saved).
2. Configure available settings, select pricing and financing, and check **Cost Breakdown**. Use [Settings and libraries](settings-and-libraries.md) to choose preset defaults and [Variable and pricing workflows](variable-workflows.md) for calculations and line items.
3. Use **Generate Proposal** and choose **Standard Proposal** for the built-in layout or **Custom** for a saved template. In **Reports**, compare the year, financing option, utility rate/fee, and units used by any customer-facing figures.
4. For a document, inspect **Present**, then use the requested PDF path. **Print / Save PDF** produces the local document. **Save PDF to Portal** attaches it to the project. Treat SignNow as a separate signing workflow. For CSV/JSON, use **Data Export**, confirm field order and live values, and inspect the exported file.

## Recover an Editor or generation freeze

1. Identify the first stage that stalls. Check **New Proposal**, design selection and import, the first usable **Editor** render, **Generate Proposal**, and **Custom/Present** in that order as applicable. A freeze before **Custom/Present** calls for checking import and calculation work before changing template HTML. A freeze confined to one template calls for testing its pages, bindings, and images in a copy.
2. If the renderer is unresponsive, recover the same tab and return to **Dashboard**. Preserve a working preset export or local formula source before changing shared definitions. If the draft may have saved, check **Saved Proposals** after recovery before generating again.
3. Reproduce once with a known responsive draft and preset, or an isolated copy when available. Hold the design and inputs steady while changing one group of formulas, import rules, or template blocks at a time. Review circular dependencies and repeated native report calls first. In the tested builds, the freeze cleared after reducing repeated cash-flow calls. The root cause remained unconfirmed. See [formula performance](formulas-and-tables.md#keep-formulas-responsive).
4. Restore the needed logic in small groups and rerun the stage that originally stalled. Where authorized, verify the normal path from import through Generate and the saved preview. Stop retrying the same configuration if it hangs again. Preserve the last responsive version and record the failing stage and the change that triggered it.

## Global settings

| Menu | What it controls |
| --- | --- |
| Presets | Reusable settings, libraries, and variables. New preset starts blank. Duplicate copies a saved preset. Load switches the active configuration. The save tray can **Update preset** or **More actions → Save as new preset** when editing a loaded preset. |
| Template Builder | Create or manage templates and pages, set page orientation and grid, edit blocks and raw HTML, and preview. See [Template Builder and charts](template-builder.md). |
| Variables | Browse and filter current inputs and calculated outputs. Define custom formulas, tables, AI variables, input variables, adders, incentives, and import adders. See [Formulas and variable tables](formulas-and-tables.md). |
| Equipment | Inverter/optimizer and other balance-of-system libraries. Project selections live in Editor. |
| Company Details | Branding, contact fields, colors, and default controls for the standard proposal, including cover and technical page visibility. |
| APIs and Credentials | AI configuration and SignNow integration. A test account showed AI generation unavailable without an OpenAI key. The manual editors can still create HTML, formulas, and exports. |
| Media Library | Upload and edit images for use in proposals. Inspect the selected project's design images and preset media if an image token resolves to nothing. |
| PDF Content Pages | Add whole PDFs before or after the proposal. Use variable conditions and check the assembled page order. |
| Line Item Visibility | Default display of base cost, adders, incentives, gross total, and net total. Use visible-only adder variables when a custom page should respect these choices. |
| Defaults and Assumptions | Utility library with flat or tiered rates, Project Builder section visibility, base or module pricing, discount and degradation rates, ground mount pricing, loan and lease/PPA libraries, and environmental factors. |

See [Settings and libraries](settings-and-libraries.md) for the configuration fields and their downstream effects.

## Persistence and portability

- The observed preset export carried settings, libraries, and variable definitions. The **Export bundle (JSON)** control is the portability path for document and export templates in the tested build, which describes them as device-local outside a bundle. Inspect the bundle contents before relying on a transfer. Keep page HTML, order and orientation, any supporting TSV, and media names with a reusable backup when the task calls for portability. The tested UI lists API keys, saved proposals, and PDF binary assets as exclusions.
- **Load** replaces the active preset configuration. **Duplicate** activated the new copy in testing. Opening a saved proposal then loaded the preset assigned to that proposal. Before updating a copy, confirm the name in the save tray. To apply the copy to a test proposal, select it from the **Editor** preset control and verify the proposal's selections and recalculated totals. Exporting a preset can provide a rollback snapshot of the formulas and settings. Preserve a separate copy of the relevant raw HTML when it matters.
- **Generate Proposal**, **Save**, and **Update preset** have different scopes. Check the template's own save control and any pending preset tray on the target build. **Discard** applies to pending settings, and **Save as new preset** creates a new configuration. Reopen the affected proposal, template, and preset after saving multi-surface work.
- Confirming the **Unsaved changes** navigation prompt can carry live Editor changes into Reports and Custom without saving them to the draft yet. Generating later can save those earlier temporary values along with the new changes. Restore the inputs or reopen the saved draft before generating a different test. Verify the reopened quantity, utility, and other fields that matter. Recheck the selected template when you return to Custom, since it can fall back to another template during navigation.
- If a preset export button succeeds but the browser download event times out, look for the newly created file in the browser's download location before exporting again. Compare the relevant fields with a baseline export when verifying a scoped change to a shared preset.
- **Download Variables** and **Download AI Context Variables** offer illustrative samples by default. Select live values only for an authorized need for actual project data.

Public Scanifly API docs expose [List proposals](https://support.scanifly.com/reference/listproposalsforcompany) and [Get proposal by ID](https://support.scanifly.com/reference/getproposalbyid) with values from the saved proposal. Use supported endpoints when available for the requested action. Live template, preset, and table editing in this workflow was verified through the Proposal Tool UI.
