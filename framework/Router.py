class Router:

    def run(app):
        
        print("Web server starting")
        
        from . import Auth
        app.register_blueprint(Auth.bp)

        #Home Page
        from application.routes.HomeRouter import HomeRouter
        app.register_blueprint(HomeRouter, url_prefix="/")

        #How It Works Page
        from application.routes.HowRouter import HowRouter
        app.register_blueprint(HowRouter, url_prefix="/howitworks")

        #Auto Survey Page
        from application.routes.SurveyRouter import SurveyRouter
        app.register_blueprint(SurveyRouter, url_prefix="/survey")


        #Itinerary Page
        from application.routes.ItineraryRouter import ItineraryRouter
        app.register_blueprint(ItineraryRouter, url_prefix="/itin")

        #Manual or Auto Page
        from application.routes.Man_AutoRouter import Man_AutoRouter
        app.register_blueprint(Man_AutoRouter, url_prefix="/man_auto")

        #Manual Page 1 - City Selection
        from application.routes.Man_Survey1Router import Man_Survey1Router
        app.register_blueprint(Man_Survey1Router, url_prefix="/man_survey1")

        #Manual Page 2 - Site Selection
        from application.routes.Man_Survey2Router import Man_Survey2Router
        app.register_blueprint(Man_Survey2Router, url_prefix="/man_survey2")

        #MakeNewItinerary 
        from makeNewItinerary import bp 
        app.register_blueprint(bp)