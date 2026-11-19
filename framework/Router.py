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

        #Berlin Page
        from application.routes.BerlinRouter import BerlinRouter
        app.register_blueprint(BerlinRouter, url_prefix="/berlin")

        #Krakow Page
        from application.routes.KrakowRouter import KrakowRouter
        app.register_blueprint(KrakowRouter, url_prefix="/krakow")

        #Venice Page
        from application.routes.VeniceRouter import VeniceRouter
        app.register_blueprint(VeniceRouter, url_prefix="/venice")

        #Amsterdam Page
        from application.routes.AmsterdamRouter import AmsterdamRouter
        app.register_blueprint(AmsterdamRouter, url_prefix="/amsterdam")

        #Munich Page
        from application.routes.MunichRouter import MunichRouter
        app.register_blueprint(MunichRouter, url_prefix="/munich")

        #Paris Page
        from application.routes.ParisRouter import ParisRouter
        app.register_blueprint(ParisRouter, url_prefix="/paris")

        #London Page
        from application.routes.LondonRouter import LondonRouter
        app.register_blueprint(LondonRouter, url_prefix="/london")

        #Rome Page
        from application.routes.RomeRouter import RomeRouter
        app.register_blueprint(RomeRouter, url_prefix="/rome")

        #Barcelona Page
        from application.routes.BarcelonaRouter import BarcelonaRouter
        app.register_blueprint(BarcelonaRouter, url_prefix="/barcelona")

        #BER_itingen
        from BER_itingen import bp
        app.register_blueprint(bp)

        #AMS_itingen
        from AMS_itingen import bp
        app.register_blueprint(bp)

        #VEN_itingen
        from VEN_itingen import bp
        app.register_blueprint(bp)

        #KRA_itingen
        from KRA_itingen import bp
        app.register_blueprint(bp)

        #MUN_itingen
        from MUN_itingen import bp
        app.register_blueprint(bp)

        #PAR_itingen
        from PAR_itingen import bp
        app.register_blueprint(bp)

        #LON_itingen
        from LON_itingen import bp
        app.register_blueprint(bp)

        #ROM_itingen
        from ROM_itingen import bp
        app.register_blueprint(bp)

        #MAN_itingen
        from MAN_itingen import bp
        app.register_blueprint(bp)
        
        #MakeNewItinerary 
        from makeNewItinerary import bp 
        app.register_blueprint(bp)