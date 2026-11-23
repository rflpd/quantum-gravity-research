"""Local time-ADM momentum and lapse tests; no boundary-state selection."""
import unittest
import numpy as np


class TimeJoinActionTests(unittest.TestCase):
    def test_local_gravity_momentum(self):
        gamma=np.array([[1.7,.2],[.2,1.2]])
        velocity=np.array([[.3,-.4],[-.4,.1]])
        direction=np.array([[.2,.7],[.7,-.3]])
        lapse,G=1.3,.8
        inverse=np.linalg.inv(gamma)
        volume=np.sqrt(np.linalg.det(gamma))
        def density(v):
            A=inverse@v/(2*lapse)
            return lapse*volume/(16*np.pi*G)*(np.trace(A@A)-np.trace(A)**2)
        K=velocity/(2*lapse)
        pi=volume/(16*np.pi*G)*(inverse@K@inverse-np.trace(inverse@K)*inverse)
        step=1e-5
        measured=(density(velocity+step*direction)-density(velocity-step*direction))/(2*step)
        self.assertAlmostEqual(measured,float(np.sum(pi*direction)),places=11)

    def test_lapse_constraint(self):
        gamma=np.array([[1.7,.2],[.2,1.2]])
        velocity=np.array([[.3,-.4],[-.4,.1]])
        inverse=np.linalg.inv(gamma)
        volume=np.sqrt(np.linalg.det(gamma))
        lapse,G,curvature=1.3,.8,-1.4
        phidot,grad2,phi,m2=.6,.2,.7,-.75
        def density(N):
            A=inverse@velocity/(2*N)
            gravity=N*volume/(16*np.pi*G)*(np.trace(A@A)-np.trace(A)**2-curvature-2)
            matter=N*volume/2*(phidot**2/N**2+grad2+m2*phi**2)
            return gravity+matter
        A=inverse@velocity/(2*lapse)
        Gnn=.5*(np.trace(A)**2-np.trace(A@A)-curvature)
        Tnn=.5*(phidot**2/lapse**2-grad2-m2*phi**2)
        predicted=volume/(8*np.pi*G)*(Gnn-1-8*np.pi*G*Tnn)
        step=1e-5
        measured=(density(lapse+step)-density(lapse-step))/(2*step)
        self.assertAlmostEqual(measured,predicted,places=10)

    def test_scalar_field_chart(self):
        for z in (.1,.7,2.):
            lapse=1/z
            volume=1/z**2
            psidot=.37
            pi_phi=volume*np.sqrt(z)*psidot/lapse
            pi_psi=np.sqrt(z)*pi_phi
            self.assertAlmostEqual(pi_psi,psidot,places=14)

    def test_periodic_shift_constraint(self):
        # A periodic slice removes edge terms without imposing the constraint.
        size = 64
        x, y = np.meshgrid(np.arange(size)*2*np.pi/size,
                           np.arange(size)*2*np.pi/size, indexing='ij')
        gamma = np.array([[1.7, .2], [.2, 1.2]])
        inverse = np.linalg.inv(gamma)
        volume, G = np.sqrt(np.linalg.det(gamma)), .8
        lapse = 1.3 + .1*np.cos(x)
        shift = np.stack([.2*np.sin(y), .1*np.cos(x)], axis=-1)
        direction = np.stack([np.sin(x), np.cos(y)], axis=-1)
        velocity = np.zeros((size, size, 2, 2))
        velocity[..., 0, 0] = .3*np.cos(x)
        velocity[..., 1, 1] = .2*np.sin(y)
        velocity[..., 0, 1] = velocity[..., 1, 0] = .1*np.sin(x+y)
        phi = np.sin(x)+.4*np.cos(y)
        grad = np.stack([np.cos(x), -.4*np.sin(y)], axis=-1)
        phidot = .6+.2*np.sin(x)
        frequencies = np.fft.fftfreq(size, d=1/size)

        def derivative(field, axis):
            shape = [1]*field.ndim
            shape[axis] = size
            return np.fft.ifft(1j*frequencies.reshape(shape)*
                              np.fft.fft(field, axis=axis), axis=axis).real

        def fields(current_shift):
            lower = current_shift @ gamma
            lie = np.stack([derivative(lower, a) for a in range(2)], axis=-2)
            K = (velocity-lie-np.swapaxes(lie, -1, -2))/(2*lapse[..., None, None])
            normal = (phidot-np.sum(current_shift*grad, axis=-1))/lapse
            return K, normal

        def action(current_shift):
            K, normal = fields(current_shift)
            raised = np.einsum('ab,...bc,cd->...ad', inverse, K, inverse)
            trace = np.einsum('ab,...ab->...', inverse, K)
            gravity = (np.sum(K*raised, axis=(-2, -1))-trace**2)/(16*np.pi*G)
            matter = .5*(normal**2+np.einsum('...a,ab,...b->...', grad, inverse, grad)-.75*phi**2)
            return np.mean(lapse*volume*(gravity+matter))*(2*np.pi)**2

        K, normal = fields(shift)
        trace = np.einsum('ab,...ab->...', inverse, K)
        pi = volume/(16*np.pi*G)*(np.einsum('ab,...bc,cd->...ad', inverse, K, inverse)
                                  -trace[..., None, None]*inverse)
        mixed = pi @ gamma
        divergence = sum(derivative(mixed[..., a, :], a) for a in range(2))
        gravity_constraint = 2*divergence
        constraint = gravity_constraint-volume*normal[..., None]*grad
        predicted = np.mean(np.sum(direction*constraint, axis=-1))*(2*np.pi)**2
        gravity_only = np.mean(np.sum(direction*gravity_constraint, axis=-1))*(2*np.pi)**2
        step = 1e-5
        measured = (action(shift+step*direction)-action(shift-step*direction))/(2*step)
        self.assertAlmostEqual(measured, predicted, places=9)
        self.assertGreater(abs(measured-gravity_only), .01)
