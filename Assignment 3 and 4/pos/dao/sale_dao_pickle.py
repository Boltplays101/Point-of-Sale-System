from pickle import load, dump
from pos.sale import Sale
from pos.sale_line_item import SaleLineItem
from pos.configuration import Configuration
from pos.exception.illegal_operation_exception import IllegalOperationException
from pos.exception.no_current_sale_exception import NoCurrentSaleException

class SaleDAO:
    def __init__(self):
        # Load configuration (autosave flag + file path)
        config = Configuration()
        self.autosave = config.autosave
        self.sales_file = config.sales_file

        # In‑memory list of all completed sales
        self.sales = []

        # The sale currently being built (None if no sale in progress)
        self.current_sale = None

        # The most recently finished sale (used by some UIs/tests)
        self.last_finished_sale = None

        # Running counters for unique sale IDs and sale‑line‑item IDs
        self.cur_sale_id = 0
        self.cur_item_id = 0

        # Load persisted sales only if autosave is enabled
        if self.autosave:
            try:
                with open(self.sales_file, 'rb') as file:
                    self.sales = load(file)
            except Exception:
                # If file missing or corrupted, start fresh
                self.sales = []

        # Recompute ID counters only if we actually loaded sales
        if self.sales:
            # Highest sale ID among loaded sales
            self.cur_sale_id = max(s.id for s in self.sales if s.id is not None)

            # Highest sale‑line‑item ID across all sales
            all_items = [
                item.code
                for sale in self.sales
                for item in sale.sale_items
            ]
            self.cur_item_id = max(all_items) if all_items else 0


    # Helper Methods

    def _save(self):
        """Persist all sales to disk (only used when autosave is enabled)."""
        with open(self.sales_file, 'wb') as file:
            dump(self.sales, file)
    
    # Sale Lookup

    def search_sale(self, index):
        """
        Return the sale at 1‑based index `index`.
        Returns None if out of range.
        """
        i = index - 1
        return self.sales[i] if 0 <= i < len(self.sales) else None

    def list_sales(self):
        """Return the full list of completed sales."""
        return self.sales
    
    # Sale Lifecycle

    def new_sale(self, sale):
        """
        Add a fully constructed sale object directly to the list.
        """
        self.sales.append(sale)
        self.cur_sale_id = self.cur_sale_id + 1
        if self.autosave:
            self._save()
    
    def initiate_sale(self):
        """
        Begin a new sale. Fails if a sale is already in progress.
        """
        if self.current_sale is not None: raise IllegalOperationException

        # Create a new empty sale with placeholder values
        self.current_sale = Sale(None, None, 0.00, 0.00, 0.00, 0.00)
        return True
    
    def cancel_current_sale(self):
        """
        Cancel the in‑progress sale and reset item ID counter.
        """
        if self.current_sale is None: raise NoCurrentSaleException
        self.current_sale = None
        self.cur_item_id = 0

        if self.autosave:
            self._save()
    
    def finish_current_sale(self):
        """
        Finalize the current sale:
        - Assign a new sale ID
        - Append to list of completed sales
        - Reset current sale + item counter
        """
        if self.current_sale is None: raise NoCurrentSaleException

        # Cannot finish an empty sale
        if self.current_sale.get_number_sale_line_items() == 0: return None

        finished_sale = self.current_sale
        self.current_sale = None

        # Assign next sale ID
        self.cur_sale_id += 1
        finished_sale.id = self.cur_sale_id

        # Reset item counter for next sale
        self.cur_item_id = 0

        # Track last finished sale
        self.last_finished_sale = finished_sale

        # Persist the completed sale
        self.sales.append(finished_sale)
        self._save()
        
        return finished_sale
    
    # Sale Line Items

    def add_sale_line_item(self, quantity, price, upc):
        """
        Add a new SaleLineItem to the current sale.
        Each item gets a unique incremental ID.
        """
        if self.current_sale is None: raise NoCurrentSaleException

        # Generate next item ID
        self.cur_item_id = self.cur_item_id + 1

        # Create and attach the item
        item = SaleLineItem(self.cur_item_id, quantity, price, upc)
        self.current_sale.add_item(item)
        return item
    
    def search_for_sale_line_item(self, index):
        """
        Retrieve a sale‑line‑item from the current sale by index.
        """
        if self.current_sale is None: raise NoCurrentSaleException
        return self.current_sale.get_sale_line_item(index)
