from pickle import *
from pos.sale import Sale
from pos.sale_line_item import SaleLineItem
from pos.configuration import Configuration
from pos.exception.illegal_operation_exception import IllegalOperationException
from pos.exception.no_current_sale_exception import NoCurrentSaleException

'''
I have tests running after I deleted the parameter of controller_self so I don't think it's relevant
'''
class SaleDAO:
    def __init__(self):
        config = Configuration()
        self.autosave = config.autosave
        self.sales_file = config.sales_file
        self.sales:list[Sale] = [] # Sales are listed in a queue.
        self.sale_line_items = []
        self.current_sale = None
        self.last_finished_sale = None
        self.cur_sale_id = 0
        self.cur_item_id = 0
        try:
            with open(self.sales_file, 'rb') as file:
                self.sales = load(file)
        except Exception as e:
            #print(e) # test prints.
            self.sales = []
        return

    ### Helper Methods
    
    def search_sale(self, index):
        i = index - 1
        return self.sales[i] if 0 <= i < len(self.sales) else None

    
    def list_sales(self):
        return self.sales
    
    def initiate_sale(self):
        if self.current_sale is not None: raise IllegalOperationException
        self.current_sale = Sale(None, None, 0.00, 0.00, 0.00, 0.00)
        with open(self.sales_file, 'wb') as file: dump(self.sales, file)
        return True
    
    def cancel_current_sale(self):
        if self.current_sale is None: raise NoCurrentSaleException
        self.current_sale = None
        self.cur_item_id = 0
        with open(self.sales_file, 'wb') as file: dump(self.sales, file)
        return
    
    def finish_current_sale(self):
        if self.current_sale is None: raise NoCurrentSaleException
        if self.current_sale.get_number_sale_line_items() == 0: return None

        finished_sale = self.current_sale
        self.current_sale = None

        self.cur_sale_id += 1
        finished_sale.id = self.cur_sale_id
        finished_sale.controller = self

        self.cur_item_id = 0

        self.last_finished_sale = finished_sale
        self.sales.append(finished_sale)

        with open(self.sales_file, 'wb') as file: 
            dump(self.sales, file)
        
        return finished_sale
    
    def add_sale_line_item(self, quantity, price, upc):
        if self.current_sale is None: raise NoCurrentSaleException
        self.cur_item_id = self.cur_item_id + 1
        item = SaleLineItem(self.cur_item_id, quantity, price, upc)
        self.current_sale.add_item(item)
        self.sale_line_items.append(item)
        return item
    
    def search_for_sale_line_item(self, index):
        if self.current_sale is None: raise NoCurrentSaleException
        if index-1 >= len(self.sale_line_items):
            return None
        item = self.sale_line_items[index-1] 
        return self.sale_line_items[index-1]