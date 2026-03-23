from pickle import *
from pos.sale import Sale
from pos.configuration import Configuration
from pos.exception.illegal_operation_exception import IllegalOperationException
from pos.exception.no_current_sale_exception import NoCurrentSaleException

'''
In the instructions, it says that the "self object in Controller 
should also be passed as a parameter of this class, so that it 
can access relevant information of the sale". I do not know what
the fuck this means, but I will leave a variable for it?
'''
class SaleDAO:
    def __init__(self, controller_self):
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
        return self.sales[index-1] if index-1 >= len(self.sales) else None
    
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
        self.last_finished_sale - finished_sale
        with open(self.sales_file, 'wb') as file: dump(self.sales, file)
        return finished_sale
    