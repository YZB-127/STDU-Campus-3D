"""Generate clean, rebuildable campus geometry. Use an ordinary Python environment with numpy & shapely >= 2.1."""
from kit import *
import siteplan as T
from sports import play
import urban,gardens,plantkits,neighborhood
import streetscape as K
import greens,fringe,extension,backdrop,express,pedestrians
from academic import gate,lecture,teaching
from central import basehall,nationalab,services
from research import library,thirdlab,ninthlab,civil
from training import training,legacy
import innovation
from residential import dorms,balcony_option,dining
from railway import trainyard,bridges,depot
from southeast import chunhui,kaiyuan,materials_centre,auditorium,international,southern_rooms
def main():
 from landmarks import register
 register()
 gate();lecture();teaching()
 basehall();nationalab();services()
 library();thirdlab();ninthlab();civil()
 training();innovation.build()
 chunhui();kaiyuan()
 materials_centre();auditorium();international();southern_rooms()
 dorms();dining();balcony_option()
 trainyard();bridges();depot()
 neighborhood.families()
 T.prepare();T.plinth();T.streets();play();urban.exterior();urban.tracks()
 plantkits.generateplants()
 gardens.park()
 K.entrance();K.traffic()
 greens.generate();greens.fixtures();fringe.border()
 extension.populate()
 backdrop.context();backdrop.western()
 express.express();pedestrians.actors()
 legacy()
 export()
if __name__=='__main__':main()
