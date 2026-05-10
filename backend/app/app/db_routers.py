class LoginLogRouter:
    log_app_label = 'accounts'
    log_database = 'nosql'

    def db_for_read(self, model, **hints):
        if model._meta.app_label == self.log_app_label:
            return self.log_database
        return None

    def db_for_write(self, model, **hints):
        if model._meta.app_label == self.log_app_label:
            return self.log_database
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if app_label == self.log_app_label:
            return db == self.log_database
        return db == 'default'
