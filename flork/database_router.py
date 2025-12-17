#class ExtraDBRouter:
#    route_app_labels = {'team', 'about'}
#
#    def db_for_read(self, model, **hints):
#        if model._meta.app_label in self.route_app_labels:
#            return 'secondary'
#        return 'default'
#
#    def db_for_write(self, model, **hints):
#        if model._meta.app_label in self.route_app_labels:
#            return 'secondary'
#        return 'default'
#
#
#    def allow_migrate(self, db, app_label, model_name=None, **hints):
#        if app_label in self.route_app_labels:
#            return db == 'secondary'
#        return db == 'default'

class ExtraDBRouter:
    route_app_labels = {'team', 'about'}

    def db_for_read(self, model, **hints):
        if model._meta.app_label in self.route_app_labels:
            return 'secondary'
        return 'default'

    def db_for_write(self, model, **hints):
        if model._meta.app_label in self.route_app_labels:
            return 'secondary'
        return 'default'

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if app_label in self.route_app_labels:
            return db == 'secondary'
        # ❌ هیچ migration سیستمی اجازه نداره بره secondary
        if db == 'secondary':
            return False
        return db == 'default'

