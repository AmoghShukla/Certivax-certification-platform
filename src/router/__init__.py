from .auth import router as AuthRouter
from .user import router as UserRouter
from .promotions import router as PromotionsRouter
from .examination_slot import router as ExaminationRouter
from .moc import router as MocRouter
from .book_examination import router as BookExaminationRouter
from .examination import router as UserExaminationRouter
from .licensure import router as LicensureRouter
from .payment import router as PaymentRouter
from .continuous_learning import router as CLRouter

all = [CLRouter, PaymentRouter, LicensureRouter, AuthRouter, UserRouter, PromotionsRouter,UserExaminationRouter, ExaminationRouter, MocRouter, BookExaminationRouter]